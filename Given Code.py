def sample_grades(src, dst): 
f = open(src) 
out = open(dst, 'r') 
total = 0 
for line in f: 
name, marks = line.split(',') 
try: 
total += marks 
out.write(name + ',' + marks) 
except: 
pass 
print('Average:', total / len(f)) 