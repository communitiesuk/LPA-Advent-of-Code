with open('input_jac.txt') as f:
    data = [d.strip() for d in f.readlines()]
    
import re

pt1 = 0
for ip in data:
    tls = False
    hypernet = False
    for a, b, c, d in zip(ip, ip[1:], ip[2:], ip[3:]):
        if a == d and b == c and a != b:
            ABBA = a + b + c + d
            tls = True
            if re.search(f"\[\w*{ABBA}\w*\]", ip):
                hypernet = True
    if tls and not hypernet:
        pt1 += 1

pt2 = 0
for ip in data:
    sls = False
    ip_no_hypernet = re.sub("\[\w*\]", "|", ip)
    hypernet = re.findall("\[\w*\]", ip)
    for a, b, c in zip(ip_no_hypernet, ip_no_hypernet[1:], ip_no_hypernet[2:]):
        if a == c and b != c :
            for ht in hypernet:
                if b + a + b in ht:
                    sls = True
    if sls:
        pt2 += 1
    
print(pt1)
print(pt2)