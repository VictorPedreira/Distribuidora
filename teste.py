arcs = [
    {
      "from_location": "A",
      "to_location": "B",
      "transit_time": 30
    },
    {
      "from_location": "B",
      "to_location": "C",
      "transit_time": 25
    },
    {
      "from_location": "C",
      "to_location": "D",
      "transit_time": 20
    },
    {
      "from_location": "D",
      "to_location": "A",
      "transit_time": 35
    },
    {
      "from_location": "A",
      "to_location": "C",
      "transit_time": 45
    },
    {
      "from_location": "B",
      "to_location": "D",
      "transit_time": 40
    }
]

def calculo_trajeto(from_location, to_location, transit_time):
        trajeto = {}
        for i in range(len(arcs)):
            trajeto[(from_location[i], to_location[i])] = transit_time[i]
       
        return trajeto
        
var_a = []
var_b = []
var_c = []
for i in range(len(arcs)):
    var_a.append(arcs[i]['from_location'])
    var_b.append(arcs[i]['to_location'])
    var_c.append(arcs[i]['transit_time'])

var_nova = calculo_trajeto(from_location=var_a, to_location=var_b, transit_time=var_c)

ordenado = dict(sorted(var_nova.items(), key=lambda item: item[1], reverse=True))

print("lista crua = ",var_nova)
print("lista tratada = ",ordenado)