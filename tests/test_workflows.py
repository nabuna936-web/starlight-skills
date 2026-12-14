import copy,importlib.util,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from argparse import Namespace
ROOT=Path(__file__).resolve().parents[1]
def mod(slug):
    folder=ROOT/'skills'/slug/'scripts';sys.path.insert(0,str(folder))
    spec=importlib.util.spec_from_file_location(slug.replace('-','_'),folder/'run.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
def sample(slug):return json.loads((ROOT/'skills'/slug/'examples/input.json').read_text(encoding='utf-8'))
class WorkflowTests(unittest.TestCase):
    def test_01_frontend_escape_and_real_anchor(self):
        slug='starlight-web-studio';m=mod(slug);c=sample(slug);c['title']='<script>alert(1)</script>'
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'out';m.build(c,Namespace(output=p));html=(p/'site.html').read_text(encoding='utf-8')
            self.assertNotIn('<script>alert(1)</script>',html);self.assertIn('href="#contact"',html)
    def test_02_frontend_rejects_javascript_contact(self):
        slug='starlight-web-studio';c=sample(slug);c['contact_url']='javascript:alert(1)'
        with self.assertRaises(ValueError):mod(slug).build(c,Namespace(output=Path('unused')))
    def test_03_web_plan_is_never_reported_as_passed(self):
        slug='starlight-browser-proof'
        with tempfile.TemporaryDirectory() as d:
            r=mod(slug).build(sample(slug),Namespace(output=Path(d)/'out',run=False,allow_remote=False))
            self.assertFalse(r['executed']);self.assertFalse(r['passed']);self.assertTrue(all(s[2]=='not_run' for s in r['steps']))
    def test_04_web_remote_target_requires_opt_in(self):
        slug='starlight-browser-proof';c=sample(slug);c['url']='https://example.com'
        with self.assertRaises(ValueError):mod(slug).validate(c)
    def test_05_sheet_formula_and_text_roundtrip(self):
        from openpyxl import load_workbook
        slug='starlight-sheet-lab';c=sample(slug);c['sheets'][0]['rows'][1][0]='=1+1'
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'out';r=mod(slug).build(c,Namespace(output=p));w=load_workbook(p/'workbook.xlsx')
            self.assertEqual(w.active['A2'].data_type,'s');self.assertEqual(w.active['B4'].value,'=SUM(B2:B3)')
            self.assertEqual(r['formulas'][0][3],'not_computed');self.assertIsNone(load_workbook(p/'workbook.xlsx',data_only=True).active['B4'].value)
    def test_06_sheet_rejects_network_formula(self):
        from openpyxl import Workbook
        with self.assertRaises(ValueError):mod('starlight-sheet-lab').setcell(Workbook().active['A1'],{'formula':'=WEBSERVICE("https://example.com")'})
    def test_07_pdf_create_extract_and_page_map(self):
        slug='starlight-pdf-desk';m=mod(slug)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);m.build(sample(slug),Namespace(output=p/'created'))
            r=m.build({'operation':'extract','sources':[str(p/'created/document.pdf')]},Namespace(output=p/'extracted'))
            self.assertEqual(len(r['page_map']),1);self.assertFalse(r['empty_text_pages']);self.assertFalse(r['ocr_executed'])
            r=m.build({'operation':'merge','sources':[str(p/'created/document.pdf')]*2},Namespace(output=p/'merged'))
            self.assertEqual(len(r['page_map']),2)
    def test_08_pdf_page_range_validated(self):
        slug='starlight-pdf-desk';m=mod(slug)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);m.build(sample(slug),Namespace(output=p/'created'))
            with self.assertRaises(ValueError):m.build({'operation':'select','sources':[str(p/'created/document.pdf')],'pages':[0]},Namespace(output=p/'invalid'))
    def test_09_word_structure_roundtrip(self):
        from docx import Document
        slug='starlight-word-desk'
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'out';mod(slug).build(sample(slug),Namespace(output=p));doc=Document(p/'document.docx')
            self.assertEqual(len(doc.tables),1);self.assertEqual(doc.paragraphs[1].style.name,'Heading 1')
    def test_10_word_cross_run_replacement_is_not_silently_flattened(self):
        from docx import Document
        slug='starlight-word-desk'
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);doc=Document();para=doc.add_paragraph();para.add_run('AB').bold=True;para.add_run('CD');doc.save(p/'source.docx')
            r=mod(slug).build({'source':str(p/'source.docx'),'replacements':[{'old':'ABCD','new':'X'}]},Namespace(output=p/'out'))
            self.assertEqual(len(r['skipped']),1);self.assertTrue(Document(p/'out/document.docx').paragraphs[0].runs[0].bold)
    def test_11_slides_notes_and_editable_text(self):
        from pptx import Presentation
        slug='starlight-slide-stage'
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'out';r=mod(slug).build(sample(slug),Namespace(output=p));deck=Presentation(p/'slides.pptx')
            self.assertEqual(len(deck.slides),2);self.assertFalse(r['rendered']);self.assertIn('合成',deck.slides[0].notes_slide.notes_text_frame.text)
    def test_12_slides_overfull_page_rejected(self):
        slug='starlight-slide-stage';c=sample(slug);c['slides'][0]['bullets']=['x']*6
        with self.assertRaises(ValueError):mod(slug).build(c,Namespace(output=Path('unused')))
    def test_13_mcp_handshake_search_and_error(self):
        slug='starlight-mcp-foundry'
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'out';mod(slug).build(sample(slug),Namespace(output=p))
            requests=[{'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-06-18'}},{'jsonrpc':'2.0','id':2,'method':'tools/list'},{'jsonrpc':'2.0','id':3,'method':'tools/call','params':{'name':'catalog_search','arguments':{'query':'核对'}}},{'jsonrpc':'2.0','id':4,'method':'tools/call','params':{'name':'catalog_search','arguments':{'query':''}}}]
            proc=subprocess.run([sys.executable,str(p/'server.py')],input='\n'.join(json.dumps(v,ensure_ascii=True) for v in requests)+'\n',capture_output=True,text=True,check=True)
            rows=[json.loads(v) for v in proc.stdout.splitlines()]
            self.assertEqual(rows[0]['result']['protocolVersion'],'2025-06-18');self.assertEqual(len(rows[1]['result']['tools']),1)
            self.assertEqual(len(json.loads(rows[2]['result']['content'][0]['text'])['matches']),2);self.assertEqual(rows[3]['error']['code'],-32602)
    def test_14_mcp_bad_params_and_notification(self):
        slug='starlight-mcp-foundry'
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'out';mod(slug).build(sample(slug),Namespace(output=p))
            proc=subprocess.run([sys.executable,str(p/'server.py')],input='{"jsonrpc":"2.0","method":"notifications/initialized"}\n{"jsonrpc":"2.0","id":5,"method":"tools/call","params":[]}\n',capture_output=True,text=True,check=True)
            rows=proc.stdout.splitlines();self.assertEqual(len(rows),1);self.assertEqual(json.loads(rows[0])['error']['code'],-32600)
    def test_15_debug_does_not_confirm_unexecuted_hypothesis(self):
        slug='starlight-bug-detective';c=sample(slug);c['hypotheses'][0]['experiment']={'result':'pending'}
        r=mod(slug).analyze(c);self.assertFalse(r['root_cause_supported_by_records']);self.assertFalse(r['experiments_executed_by_script'])
    def test_16_debug_unknown_evidence_rejected(self):
        slug='starlight-bug-detective';c=sample(slug);c['hypotheses'][0]['evidence_ids']=['missing']
        with self.assertRaises(ValueError):mod(slug).analyze(c)
    def test_17_writing_protects_numbers_and_quotes(self):
        slug='starlight-voice-editor';c=sample(slug);c['revision']=c['revision'].replace('29','39').replace('目前仍是测试版','正式版')
        r=mod(slug).analyze(c);self.assertFalse(r['ready_for_human_review']);self.assertEqual({v['kind'] for v in r['protected_changes']},{'numbers','quotes'})
    def test_18_writing_no_revision_is_not_finished(self):
        r=mod('starlight-voice-editor').analyze({'text':'一段普通文字。'})
        self.assertFalse(r['revision_provided']);self.assertFalse(r['ready_for_human_review'])
    def test_19_research_window_future_unknown_and_dedup(self):
        slug='starlight-research-radar';c=sample(slug);s=copy.deepcopy(c['sources'][0]);s['id']='s3';s['url']+='?utm_source=demo';c['sources'].append(s)
        s=copy.deepcopy(s);s['id']='s4';s['url']='https://example.net/future';s['published_on']='2026-12-16';c['sources'].append(s)
        r=mod(slug).analyze(c);self.assertEqual(r['window_start'],'2026-11-16');self.assertEqual(r['sources'][1]['status'],'unknown_date');self.assertEqual(r['sources'][2]['duplicate_of'],'s1');self.assertEqual(r['sources'][3]['status'],'future');self.assertFalse(r['live_search_executed'])
    def test_20_research_missing_citation_rejected(self):
        slug='starlight-research-radar';c=sample(slug);c['claims'][0]['source_ids']=['absent']
        with self.assertRaises(ValueError):mod(slug).analyze(c)
if __name__=='__main__':unittest.main()
