event_a = {101, 102, 103, 104}
event_b = {103, 104, 105, 106}
eshterak = event_a & event_b
ejtema = event_a | event_b
tafazol_a = event_a - event_b
tafazol_b = event_b - event_a
print("eshterak:", eshterak)
print("ejtema:", ejtema)
print("tafazol A:", tafazol_a)
print("tafazol B:", tafazol_b)