endMs = 10000
startMs = 0
tempo = 120

difference = endMs - startMs
tempoInMs = (60 / tempo) * 1000

measuresNeeded = difference / tempoInMs
print(f"Measures Needed: {measuresNeeded}")