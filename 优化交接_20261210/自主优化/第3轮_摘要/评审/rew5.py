import re,pickle
R='skill_v5/'
def rd(p): return open(R+p,encoding='utf-8').read()
def wr(p,s): open(R+p,'w',encoding='utf-8',newline='\n').write(s)
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
rows=[l.split('|') for l in open('code.tsv',encoding='utf-8')]
m=[r[2].split()[1] for r in rows if r[1]=='M']; print(len(m),sum(c!='B' for c in m))
p='nature-shared/core/robotics-logic-skeletons.md'; s=rd(p)
s=sub(s,'After a method opening, 21 of 27 have no such sentence and 6 have one; the design follows at once |',
        'After a method opening, 21 of 27 have no such sentence and 6 have one |')
i=s.index('**Length.** 150–200 words, or'); j=s.index('**Variant.** A paper whose contribution',i)
s=s[:i]+'''**Order.** After a method opening, the second sentence is already a design or the
difference it makes (22 of 27). The core design comes there when it can be
understood at that point (P05, P09); otherwise the designs follow the order in
which each uses the result of the one before (P17, G10), so that the core design
arrives with its need already visible.

**Writing the outline.** The amount of content is decided here, before any
English.
1. State the core claim in one sentence: what is proposed, its key idea and its
   main advantage.
2. Mark each part of the method as borrowed, own or core, which sets its depth.
3. Lay out about seven sentences: the opening; the core design in one or two;
   each other design the claim depends on in one, with a borrowed tool as a clause
   of the design that uses it; the guarantee; the evidence. When the material asks
   for more, keep what the core claim depends on and leave the rest to the
   contribution list.
4. For each sentence, give its function, the need or object it takes up, the
   evidence behind it, and the A09 sentence with the same function that it will
   follow.

**Length.** Seven sentences of ordinary length give 150–180 words, where most of
the 60 abstracts lie (median 154, middle half 135–174); 200 words, or the
journal's limit, is the upper bound.

'''+s[j:]
wr(p,s)

p='nature-shared/core/robotics-writing-examples.md'; s=rd(p)
s=sub(s,'''**The key idea of the core design**
''','''**One design feeding the next** (the object handed over is named again)
- "Besides, a neural-network-based controller is designed for the robot to track the trajectories generated from the motion model." (P17)
- "First, an admittance model is creatively applied to generate reference trajectory online for each manipulator according to the desired path of the rigid object, which is the reference input of the controller." (Admittance-based cooperative control)
- "With the learned neural energy function, a globally asymptotically stable ADS with predefined position constraint is further formulated." (R13)
- "These two components are then integrated into the admittance model to construct a highlevel interaction strategy that generates compliant reference trajectories for smooth and stable collaboration." (Neural adaptive admittance control)

**The key idea of the core design**
''')
s=sub(s,'''**The guarantee**
''','''**The guarantee** (the name of the property is enough)
- "Furthermore, the uniform convergence of the system is proved by Lyapunov’s method." (Neural learning framework)
- "Through Lyapunov’s theory, the system is proved to be stable, and all the states are bounded." (G08)
''')
wr(p,s)

p='nature-writing/static/fragments/section/abstract.md'; s=rd(p)
s=sub(s,'''Aim for 150–200 words unless the journal sets a limit. Length comes from the
choice of content.
''','''Lay the content out as about seven sentences before writing any English (LS02);
this gives 150–180 words, with 200 or the journal's limit as the upper bound.
''')
wr(p,s)
p='nature-polishing/static/fragments/section/abstract.md'; s=rd(p)
s=sub(s,'''- **The length.** 150–200 words unless the journal sets a limit, reached through
  the choice of content.
''','''- **The amount of content.** About seven sentences, which gives 150–180 words, with
  200 or the journal's limit as the upper bound. A longer draft carries content
  that the core claim does not depend on; return that content to the later
  sections, and keep the sentences that remain at natural length.
''')
wr(p,s)
p='nature-shared/core/abstract-delivery.md'; s=rd(p)
s=sub(s,'requirement, otherwise 150–200 words.','requirement, otherwise the length given in LS02.')
wr(p,s)
T=[re.sub(r'[^a-z0-9]','',v.lower()) for v in pickle.load(open('abs.pkl','rb')).values()]
s=rd('nature-shared/core/robotics-writing-examples.md'); s=s[s.index('### A09'):s.index('**Use.** Prefer')]
q=re.findall(r'^- "(.+?)" \(',s,re.M); print(len(q),'missing',sum(not any(re.sub(r'[^a-z0-9]','',x.lower()) in t for t in T) for x in q))
