import re,pickle
R='skill_v6/'
def rd(p): return open(R+p,encoding='utf-8').read()
def wr(p,s): open(R+p,'w',encoding='utf-8',newline='\n').write(s)
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
p='nature-shared/core/robotics-logic-skeletons.md'; s=rd(p)
s=sub(s,'''proposed, which idea makes it work, what property or ability it therefore has,
and what shows this.''','''proposed, why it is needed, which idea makes it work, what property or ability it
therefore has, and what shows this.''')
s=sub(s,'| Difference | The one point where the work departs from existing methods |',
 '| Difference | The difference that the core design makes: what in the existing way of working causes the difficulty, and what this method does instead |')
s=sub(s,'''- The core design, usually one, also gives its **key idea**: which information
  it uses, or what it changes in the structure of the problem (P05, "an integration of the
  historic data of NN regression such that information of the estimate error can
  be utilized to improve the convergence").''','''- The core design, usually one, also gives its **key idea**: which information
  it uses, or what it changes in the structure of the problem (P05, "an
  integration of the historic data of NN regression such that information of the
  estimate error can be utilized to improve the convergence").''')
i=s.index('**What links the sentences.**'); j=s.index('**Writing the outline.** The amount',i)
s=s[:i]+'''**Why this method.** The difficulty on the page is the one that the key idea of
the core design answers, and it leads to this design rather than to its general
class. It takes one sentence or less, in one of three places: the difficulty named
in the opening; the difference, which gives the cause in the existing way of
working and what the new method does about it (G08, "Compared with the trajectory
iteration algorithm based on time domain, which requires maintaining a fixed
motion speed for each iteration, the proposed method can remove this
limitation"); or, after a problem opening, the problem itself (R13, where
the accuracy lost to the stability guarantee is what the learned certificate
recovers). When a paper differs from existing work in several ways, the abstract
uses the difference its core design makes. The reason is complete when a reader
who knows the other routes sees why they do not serve.

**What links the sentences.** Each design answers a need that is already on the
page: the task, the difficulty, or what the previous design leaves open (G10,
"To ensure the stability, a minimal complementary input is designed"; P17, the
controller tracks the trajectories that the motion model generates). After a
method opening, the second sentence is already a design or the difference (22 of
27). The core design comes as early as it can be understood (P05, P09), and the
other designs follow the order in which each uses the result of the one before
(P17, G10). With the needs visible, a list of modules becomes an argument.

'''+s[j:]
s=sub(s,'''1. State the core claim in one sentence: what is proposed, its key idea and its
   main advantage.''','''1. State the core claim in one sentence: the difficulty, what is proposed, its key
   idea and its main advantage. Difficulty and key idea fit each other as question
   and answer.''')
s=sub(s,'''3. Lay out about seven sentences: the opening; the core design in one or two;
''','''3. Lay out about seven sentences: the opening; the reason, where the opening does
   not already give it; the core design in one or two;
''')
wr(p,s)
p='nature-writing/static/fragments/section/abstract.md'; s=rd(p)
s=sub(s,'''its subject: the reader learns what is proposed, which idea makes it work, what
it therefore achieves, and what shows this. A working''','''its subject: the reader learns what is proposed, why it is needed, which idea
makes it work, what it therefore achieves, and what shows this. A working''')
s=sub(s,'''Write one sentence, for yourself, that states the core claim: what is proposed,
its key idea and its main advantage. Then give''','''Write one sentence, for yourself, that states the core claim: the difficulty, what
is proposed, its key idea and its main advantage. The difficulty is the one that
the key idea answers, so that the reader sees why this method is needed. Then give''')
s=sub(s,'''method, object, task and conditions, and the design follows at once. LS02 says
when to open with the problem instead.''','''method, object, task and conditions, and the next sentence is already the
difference or a design. LS02 says when to open with the problem instead.''')
wr(p,s)
p='nature-polishing/static/fragments/section/abstract.md'; s=rd(p)
s=sub(s,'''its subject: the reader learns what is proposed, which idea makes it work, what
it therefore achieves, and what shows this. Follow''','''its subject: the reader learns what is proposed, why it is needed, which idea
makes it work, what it therefore achieves, and what shows this. Follow''')
s=sub(s,'''- **The novelty.** The key idea of the core design and its main advantage are on
  the page, stated concretely and next to each other.''','''- **The novelty.** The difficulty, the key idea that answers it and the main
  advantage are on the page, stated concretely, and all three concern the core
  design.''')
wr(p,s)
n=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
T=[n(v) for v in pickle.load(open('abs.pkl','rb')).values()]
s=rd('nature-shared/core/robotics-logic-skeletons.md'); s=s[s.index('## LS02'):s.index('## LS03')]
print('quotes missing:',[x[:50] for x in re.findall(r'"([^"]+)"',s) if not any(n(x) in t for t in T)])
