citylist = ["Bhopal","indore","jabalpur","mumbai","nagpur","raisen","ahmedabad","hoshangabad"]
print(citylist[0:4])
print(citylist[4:])
citylist.append("delhi")
citylist.remove(citylist[0])
print(citylist)

citylist=tuple(citylist)

print(type(citylist))