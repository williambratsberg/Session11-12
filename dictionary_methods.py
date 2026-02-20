d = {"yes":"si", "no":"no", "one":"uno", "two":"dos", "tree":"arbol" }
print(dir(d))

# get tells you if the key is in the dictionary
# print(d["carrot"])

print(d.get("carrot", "undefined"))
print(d.get("tree", "undefined"))

# keys and values gives you the list of keys and values
print(d.values())
print(list(d.values()))
print(d.keys())


print(d.items())
print(d.pop("yes"))
print(d)
#if there is no definition: it sets car : coche
print(d.setdefault("car", "coche"))
# the definition is already there, therefore returns: coche
print(d.setdefault("car", "automovil"))

# TOP 5
# 1: the, 2: a, 3: of, 4: if, 5: and