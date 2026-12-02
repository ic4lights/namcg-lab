import re
p = r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\157-a-h3-state-compatibility\review-r1.md"
data = open(p, 'rb').read()
blocks = re.findall(rb'```\n(.*?)\n```', data, re.S)
print('num fenced blocks:', len(blocks))
block = blocks[0]
print(repr(block))
print('block bytes:', len(block))
