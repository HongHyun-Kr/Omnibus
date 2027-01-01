import zipfile, os, json, sys
# Usage: put the three combined docx exports (A_all.docx, B_all.docx, C_all.docx) in this folder,
# then run `python3 split.py`. Output: out/content.json + out/img/*.webp (copy into ../../site/).
from lxml import etree
import conv
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def split(docx,outdir,n):
    os.makedirs(outdir,exist_ok=True)
    z=zipfile.ZipFile(docx);doc=etree.fromstring(z.read('word/document.xml'))
    body=doc.find(W+'body');kids=list(body)
    sect=[k for k in kids if k.tag==W+'sectPr'];kids=[k for k in kids if k.tag!=W+'sectPr']
    def isH1(e):
        if e.tag!=W+'p':return False
        ps=e.find(W+'pPr/'+W+'pStyle');return ps is not None and ps.get(W+'val')=='Heading1'
    idx=[i for i,e in enumerate(kids) if isH1(e)];assert len(idx)==n,(len(idx),n)
    paths=[]
    for j,st in enumerate(idx):
        en=idx[j+1] if j+1<n else len(kids)
        for k in list(body):body.remove(k)
        for e in kids[st:en]:body.append(e)
        for s in sect:body.append(s)
        xml=etree.tostring(doc,xml_declaration=True,encoding='UTF-8',standalone=True)
        p=f'{outdir}/t{j:02d}.docx'
        with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as o:
            for it in z.infolist():
                o.writestr(it.filename, xml if it.filename=='word/document.xml' else z.read(it.filename))
        paths.append(p)
    return paths
A=('A','AMAT PSE','VmQMZ1DXS5EVvmAkPvfSKh','A_all.docx',[
 ('56b00079-f1e4','목차','a0',None),('cb8f0193-21ef','PART I AMAT 이해하기','b1',None),
 ('732953b5-9670','Ch01 AMAT 사업·조직 구조','c01','cb8f0193-21ef'),('c772a97c-5132','Ch02 공식 사이트로 본 제품·기술·서비스','c02','cb8f0193-21ef'),
 ('b92f2ba6-3523','Ch03 IPC 내부의 PDC와 POC','c03','cb8f0193-21ef'),('a151ead8-8066','Ch04 공정 장비 Portfolio','c04','cb8f0193-21ef'),
 ('b55c7fc6-3e76','Ch05 I&M 제품군','c05','cb8f0193-21ef'),('546e68f1-7e83','Ch06 실적과 공시','c06','cb8f0193-21ef'),
 ('fde2ff5a-c201','Ch07 뉴스룸 주요 이슈','c07','cb8f0193-21ef'),('509f2da4-2cc0','Ch08 R&D 시설과 EPIC','c08','cb8f0193-21ef'),
 ('243c2d39-5fca','Ch09 공식 유튜브 채널 영상','c09','cb8f0193-21ef'),('7e288715-fac0','Ch10 AMAT 발행 자료','c10','cb8f0193-21ef'),
 ('3ff1fd40-1838','PART II 포지션 이해하기','b2',None),('6e3b4e58-aa5e','Ch01 PSE','c01','3ff1fd40-1838'),('5593ee36-bb36','Ch02 현직자 인터뷰','c02','3ff1fd40-1838'),('db9aafa6-7653','Ch03 MesoVision','c03','3ff1fd40-1838'),
 ('5fcb92cc-58ad','PART III 자소서/이력','b3',None),('1adb2b51-a599','Ch01 Research Statement','c01','5fcb92cc-58ad'),('7f297006-8eb0','Ch02 계측 장비 활용 경험','c02','5fcb92cc-58ad'),('344cee10-ad08','Ch03 공정 실습 이력','c03','5fcb92cc-58ad'),
 ('3c511caf-df26','PART IV 면접 Q&A','b4',None),
 ('c5a58e70-89db','Ch01 자기소개·지원동기','c01','3c511caf-df26'),('d5a31f3f-dd67','Ch02 이력서','c02','3c511caf-df26'),('b2a63ed7-2d6e','Ch03 성격·가치관','c03','3c511caf-df26'),
 ('67eb15a9-3f73','Ch04 경험·협업','c04','3c511caf-df26'),('f8f629af-0bc0','Ch05 상황 판단','c05','3c511caf-df26'),('8ab82350-6b1d','Ch06 조직관·사회 이슈','c06','3c511caf-df26'),
 ('fd7ad0c5-9dbe','Ch07 연구·자소서 심층','c07','3c511caf-df26'),('31507e40-0fd6','Ch08 직무·회사 이해','c08','3c511caf-df26'),('b25b306c-8225','Ch09 공정·계측 지식','c09','3c511caf-df26'),('ab27b688-bb7f','Ch10 영어 질문','c10','3c511caf-df26'),
 ('cfa0591f-af5a','PART V 역량진단 문제은행','b5',None),
 ('e3c6f4de-b1ad','Ch01 트러블슈팅·원인 분리','c01','cfa0591f-af5a'),('89f654a3-3ee3','Ch02 데이터 해석·수리·통계','c02','cfa0591f-af5a'),('55c44379-d21f','Ch03 공정·물리·장비 기초','c03','cfa0591f-af5a'),
 ('0679fbb7-d45d','Ch04 고객 대응·우선순위','c04','cfa0591f-af5a'),('4721a3d2-7dc5','Ch05 안전·윤리·보안','c05','cfa0591f-af5a'),('e3a9ff30-ae98','Ch06 논리 추론·실험 설계','c06','cfa0591f-af5a')])
B=('B','[렛유인] 반도체 장비','Ww3RxsvzA992gJBTPZnzqb','B_all.docx',[
 ('f3299f0e-8b7d','목차','a0',None),
 ('7bd9b840-902d','PART 01 반도체 입문','b1',None),('cb4b15f2-2f54','Ch01 반도체 알아보기','c01','7bd9b840-902d'),('a671362e-c828','Ch02 반도체 산업','c02','7bd9b840-902d'),('a7ef5128-66e1','Ch03 반도체 장비 산업','c03','7bd9b840-902d'),
 ('77aa461d-4795','PART 02 반도체 장비의 이해','b2',None),('870ab7ff-5c49','Ch01 반도체 제조 공정과 반도체 장비 (전공정)','c01','77aa461d-4795'),('aac541a2-6ec1','Ch02 반도체 제조 공정과 반도체 장비 (후공정)','c02','77aa461d-4795'),
 ('7fabf3ca-7ccd','PART 03 반도체 장비 요소 기술','b3',None),('8fe8b0b6-da78','Ch01 반도체 장비 요소 기술의 개요','c01','7fabf3ca-7ccd'),('7113d62e-2352','Ch02 진공','c02','7fabf3ca-7ccd'),('5ded37c8-01ef','Ch03 플라즈마','c03','7fabf3ca-7ccd'),('05e74edf-8c43','Ch04 공압','c04','7fabf3ca-7ccd'),('61ecd72e-bb96','Ch05 온도(RTP)','c05','7fabf3ca-7ccd'),('e7fbc4c8-b15f','Ch06 센서','c06','7fabf3ca-7ccd'),
 ('b5e8cefb-53f2','PART 04 반도체 장비 부품의 이해','b4',None),('7f20cfde-103c','Ch01 주요부','c01','b5e8cefb-53f2'),('4d5d7645-bbc7','Ch02 주변부','c02','b5e8cefb-53f2'),
 ('722626bd-0776','PART 05 반도체 장비 제작 과정','b5',None),('e7a7b4e3-e108','Ch01 컨셉 설계','c01','722626bd-0776'),('8de34aa7-66c3','Ch02 설계','c02','722626bd-0776'),('90e2fef3-642a','Ch03 조립','c03','722626bd-0776'),('cf3ed079-a121','Ch04 양산대응(셋업, 유지보수)','c04','722626bd-0776'),
 ('1ed79047-d1e6','PART 06 반도체 장비사 알아보기','b6',None),('fcb6cbef-9053','Ch01 대표 장비사(AMAT 등)','c01','1ed79047-d1e6'),('562574a3-cb74','Ch02 자소서','c02','1ed79047-d1e6'),('62a61e71-1ba1','Ch03 면접','c03','1ed79047-d1e6'),
 ('e972e449-29f7','퀴즈 기록','z1',None)])
C=('C','[렛유인] 반도체 기출','ALJbr8YoQ2tGXKh9qDW2hC','C_all.docx',[('62d75368-7230', '목차', 'a0', None), ('d31a97e9-a893', 'PART 01 반도체 소자', 'b1', None), ('5deac20e-8350', 'Ch01 에너지 밴드와 반도체 소재', 'c01', 'd31a97e9-a893'), ('73978999-61c9', 'Ch02 PN 접합', 'c02', 'd31a97e9-a893'), ('bbda82c6-a548', 'Ch03 MOSFET', 'c03', 'd31a97e9-a893'), ('da0f9733-7838', 'Ch04 MOSFET 미세화와 SCE', 'c04', 'd31a97e9-a893'), ('131c0c25-5e10', 'Ch05 MOSFET 요소 기술', 'c05', 'd31a97e9-a893'), ('38397ebe-ab79', 'Ch06 DRAM', 'c06', 'd31a97e9-a893'), ('bf59d978-9f51', 'Ch07 NAND Flash', 'c07', 'd31a97e9-a893'), ('1473d64e-c3ff', 'Ch08 메모리 비교와 차세대 메모리', 'c08', 'd31a97e9-a893'), ('bfb32b2a-aa3c', 'PART 02 반도체 공정', 'b2', None), ('4f7321e0-adf3', 'Ch01 공정 기초', 'c01', 'bfb32b2a-aa3c'), ('140fefc9-d6f8', 'Ch02 플라즈마 기초', 'c02', 'bfb32b2a-aa3c'), ('9058c1cc-cd6e', 'Ch03 포토 공정', 'c03', 'bfb32b2a-aa3c'), ('a63373ec-c4e6', 'Ch04 식각 공정', 'c04', 'bfb32b2a-aa3c'), ('35a02b83-cb3c', 'Ch05 박막 공정', 'c05', 'bfb32b2a-aa3c'), ('29fa11ba-7f01', 'Ch06 금속 공정', 'c06', 'bfb32b2a-aa3c'), ('8c2cdf4b-d72e', 'Ch07 산화 공정', 'c07', 'bfb32b2a-aa3c'), ('dcbc6a4a-8810', 'Ch08 이온주입 공정', 'c08', 'bfb32b2a-aa3c'), ('fbb01a71-019f', 'Ch09 CMP 공정', 'c09', 'bfb32b2a-aa3c'), ('f6712ecd-dfc2', 'Ch10 세정 공정', 'c10', 'bfb32b2a-aa3c'), ('b327e011-ec5a', 'PART 03 테스트 및 패키징', 'b3', None), ('df9ecc12-bc98', 'Ch01 반도체 테스트 공정', 'c01', 'b327e011-ec5a'), ('3f59aa33-9b7a', 'Ch02 반도체 패키징 공정', 'c02', 'b327e011-ec5a'), ('0fe19698-42bb', 'PART 04 반도체 장비', 'b4', None), ('571d2e05-fc8f', 'Ch01 어플라이드 머티어리얼즈', 'c01', '0fe19698-42bb'), ('c9667132-9009', 'Ch02 ASML', 'c02', '0fe19698-42bb'), ('96a379e0-33f4', 'Ch03 TEL', 'c03', '0fe19698-42bb'), ('55ec2eea-347f', 'Ch04 램리서치', 'c04', '0fe19698-42bb'), ('56cd5176-7e31', 'Ch05 세메스', 'c05', '0fe19698-42bb'), ('0e2d807d-a188', 'Ch06 원익IPS', 'c06', '0fe19698-42bb')])
out=[]
for did,name,src,f,tabs in (A,B,C):
    ps=split(f,'split_'+did,len(tabs))
    D={'id':did,'name':name,'src':src,'tabs':[]}
    for (tid,tn,o,par),p in zip(tabs,ps):
        D['tabs'].append({'id':tid,'name':tn,'order':o,'parent':par,'html':conv.convert(tid,p)})
    out.append(D)
import shutil;shutil.rmtree(conv.OUT+'/img');os.makedirs(conv.OUT+'/img')
# rerun to regenerate only used images
out=[]
for did,name,src,f,tabs in (A,B,C):
    ps=[f'split_{did}/t{j:02d}.docx' for j in range(len(tabs))]
    D={'id':did,'name':name,'src':src,'tabs':[]}
    for (tid,tn,o,par),p in zip(tabs,ps):
        D['tabs'].append({'id':tid,'name':tn,'order':o,'parent':par,'html':conv.convert(tid,p)})
    out.append(D)
json.dump(out,open(conv.OUT+'/content.json','w'),ensure_ascii=False)
print(sum(len(t['html']) for d in out for t in d['tabs']), len(os.listdir(conv.OUT+'/img')))
for d in out:
    for t in d['tabs']: print(d['id'],t['name'][:30],'|',t['html'][:70].replace('\n',' '))
