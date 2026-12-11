import json, random
R=random.Random(7)
PIN=("None of","All of","Both ","No correction","No error","No dependency")
def parse(fn,n=50):
    out=[]; ctx=None
    for ln in open(fn,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        if ln.startswith('@@'):
            ctx=ln[2:].strip().replace('\\n','\n') or None; continue
        p=[x.strip() for x in ln.split(' | ')]
        if ln.startswith('!'):
            assert len(p)==9,(fn,ln)
            q=dict(t=p[0][1:],q=p[1],o=p[2:7],a=int(p[7])-1,e=p[8])
        else:
            assert len(p)==8,(fn,ln,len(p))
            correct=p[2]; opts=p[2:7]
            pinned=[o for o in opts if o.startswith(PIN)]
            free=[o for o in opts if o not in pinned]; R.shuffle(free)
            o=free+pinned
            q=dict(t=p[0],q=p[1],o=o,a=o.index(correct),e=p[7])
        assert len(set(q['o']))==5,(fn,ln)
        assert 0<=q['a']<5
        if ctx and q['t'] in('Sentence rearrangement','Reading comprehension','Cloze test'): q['ctx']=ctx
        out.append(q)
    assert len(out)==n,(fn,len(out))
    return out
secs=[
 dict(id='pk',name='Professional Knowledge',short='PK',marks=1,secs=2250,syllabus='DBMS keys, functional dependencies, normalization',qs=parse('pk.txt')),
 dict(id='lr',name='Reasoning',short='LR',marks=1,secs=2250,syllabus='Direction sense: paths, turns, shadows, paragraph sets',qs=json.load(open('reasoning.json'))),
 dict(id='qa',name='Quantitative Aptitude',short='QA',marks=1,secs=2250,syllabus='Approximation',qs=json.load(open('quant.json'))),
 dict(id='el',name='English Language',short='EL',marks=0.5,secs=2250,syllabus='Error detection, fill in the blanks, rearrangement, RC, cloze',qs=parse('en.txt')),
 dict(id='fa',name='Financial Awareness',short='FA',marks=1,secs=1125,syllabus='RBI and monetary policy',qs=parse('fa.txt')),
 dict(id='ck',name='Computer Knowledge',short='CK',marks=0.5,secs=1125,syllabus='Fundamentals, memory, networking, MS Office, security',qs=parse('ck.txt')),
]
TESTS=[]
def add_test(id,title,date,note,secs):
    json.dump(dict(id=id,title=title,date=date,negative=0.25,sections=secs),open(f'../tests/{id}.json','w'),ensure_ascii=False)
    TESTS.append(dict(id=id,title=title,date=date,file=f'tests/{id}.json',note=note,
        sections=[dict(id=s['id'],name=s['name'],short=s['short'],n=len(s['qs']),marks=s['marks'],secs=s['secs'],syllabus=s['syllabus']) for s in secs]))

add_test('day1','Day 1 Practice Set','2026-11-12','Approximation, direction sense, RBI and monetary policy, DBMS keys and normalization, plus English and computer basics',secs)

# Parsed after Day 1 so Day 1's option order stays the same.
pk26=[dict(id='pk',name='Professional Knowledge',short='PK',marks=1,secs=2250,
  syllabus='XSS, SHA-256, certificates, MITM, HAVING, BCNF, lossless join, linked list, AVL, A*, PCA, Kubernetes, blockchain, C++/Java/C#, sliding window, TCP window, subnetting, CRC, grep, CPU time, cyclomatic complexity, DPDP Act',
  qs=parse('pk_so26.txt'))]
add_test('pk-so26','PK Set: SO IT Mains 2026 pattern','2026-11-14','Topics and numericals from the IBPS SO IT Mains paper of 1 Nov 2026, moderate to hard',pk26)

d12=[
 dict(id='pk',name='Professional Knowledge',short='PK',marks=1,secs=1800,syllabus='OS scheduling and memory, networks, DBMS transactions and SQL, data structures, software engineering, security, architecture numericals',qs=parse('pk_d12.txt',40)),
 dict(id='ck',name='Computer Knowledge',short='CK',marks=0.5,secs=900,syllabus='MS Word, Excel, PowerPoint, shortcuts, memory, hardware, internet, number system, security',qs=parse('ck_d12.txt',40)),
 dict(id='el',name='English Language',short='EL',marks=0.5,secs=1800,syllabus='Error detection, fill in the blanks, vocabulary, idioms, sentence improvement, cloze',qs=parse('en_d12.txt',40)),
 dict(id='ga',name='General / Financial Awareness',short='GA',marks=1,secs=900,syllabus='December 2026 RBI policy, RRBs, NABARD, priority sector, NPA, Basel, payments, schemes, money market',qs=parse('ga_d12.txt',40)),
]
add_test('day12','Day 12: PK, Computer, English, GA','2026-12-11','Exam-size sections (40 questions each) with exam timings: PK 30 min, Computer 15 min, English 30 min, GA 15 min',d12)

json.dump(dict(exam='IBPS RRB Officer Scale II (IT)',examDate='2026-12-20',tests=TESTS),open('../tests/index.json','w'),ensure_ascii=False)
from collections import Counter
for s in secs+pk26+d12: print(s['id'],len(s['qs']),Counter(q['a'] for q in s['qs']))
