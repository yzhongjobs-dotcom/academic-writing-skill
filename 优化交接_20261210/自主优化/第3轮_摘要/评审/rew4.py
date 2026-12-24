R='skill_v3/'
def rd(p): return open(R+p,encoding='utf-8').read()
def wr(p,s): open(R+p,'w',encoding='utf-8',newline='\n').write(s)
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)

p='nature-shared/core/robotics-logic-skeletons.md'; s=rd(p)
s=sub(s,'| Guarantee | The property that is proved | One sentence (16 papers), a clause of a design sentence, or nothing when the theory is not a contribution |',
        '| Guarantee | The name of the property that is proved | One sentence (16 papers), a clause of a design sentence, or nothing when the theory is not a contribution |')
s=sub(s,'| Evidence | Platform or task, and the finding | One sentence in 44 papers, two in 10 |',
        '| Evidence | Platform or task, and the one conclusion that supports the core claim | One sentence in 44 papers, two in 10; the closing evidence sentence of the 37 has a median of 19 words |')
s=sub(s,'''- The core design also gives its **key idea**''','''- The core design, usually one, also gives its **key idea**''')
s=sub(s,'''Equations, update steps, derivations and parameters stay in the later sections.
''','''- The **guarantee** and the **evidence** are told as conclusions: the property by
  its name ("semiglobally uniformly ultimately bounded", "practical fixed-time
  convergence"), the experiments by what they establish about the core claim. A
  condition enters when it is itself the advance, as in G01, "under interval
  excitation that is much weaker than persistent excitation".

Equations, update steps, derivations, parameters, the assumptions of a theorem
and the details of the trials stay in the later sections.
''')
s=sub(s,'''One main advantage carries the abstract. The comparison is with a class of
methods''','''One main advantage carries the abstract: the one that the key idea of the core
design produces. It is stated with that design, the opening may announce it, and
the evidence confirms it. What a supporting design achieves is told as its role or
property in its own sentence. The comparison is with a class of
methods''')
s=sub(s,'''**Length.** 150–200 words, or the journal's limit. The middle half of the 60
abstracts runs from 135 to 174 words, in about seven sentences.''','''**Length.** 150–200 words, or the journal's limit. The middle half of the 60
abstracts runs from 135 to 174 words, in about seven sentences, and most of
these words go to the method.''')
wr(p,s)

ev='''## Evidence and guarantees

Both are told as conclusions. The evidence sentence names the platform or task
and the one finding that confirms the main advantage; findings that support the
same claim become one statement, and a second finding is given when the core claim
has a second part that needs it. A number is given when it is itself the main
claim or the reader cannot judge the finding without it.

`Numerical simulation results demonstrate …` (A07) is the default realization
for supported numerical findings, and `Experimental studies are also carried out
to …` (A04) for the purpose of an actual experimental study; a study purpose is
not a demonstrated result. Another approved main-reference realization may fit
the evidence and established style better.

A theoretical guarantee is given by the name of the property and the object that
has it. Choose the name and the finding so that they are true as they stand:
boundedness is called boundedness, the convergence of an estimator is stated of
the estimator, and a comparison names what was compared. Assumptions, gain
conditions, numbers of subjects and trial settings then stay in the sections that
report them; a condition enters the abstract when relaxing it is the advance.

'''
for p in('nature-writing/static/fragments/section/abstract.md','nature-polishing/static/fragments/section/abstract.md'):
    s=rd(p); i=s.index('## Evidence and guarantees'); j=s.index('## Delivery check'); s=s[:i]+ev+s[j:]; wr(p,s)

p='nature-shared/core/abstract-delivery.md'; s=rd(p)
i=s.index('- Attach a model assumption'); j=s.index('Repair determinate mismatches')
s=s[:i]+'''- Check that each guarantee and each finding is true as it stands: the property
  carries its exact name and object, and the finding claims what the study showed.
  Correct an overstated one by choosing the exact name or the narrower verb;
  assumptions and trial settings stay in the sections that report them.
- Give the verification as the conclusion that supports the core claim. Findings
  with the same support function become one statement.

'''+s[j:]
wr(p,s)
