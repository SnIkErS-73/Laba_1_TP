with open("sport_for_python.txt", "r", encoding='cp1251') as file:
    data = file.read()

mass = []

lines = data.strip().split('\n')
for line in lines[1:]:
    columns = line.split('\t')
    if len(columns) > 3:
        sports = columns[3]
        for sport in sports.split(','):
            clean_sport = sport.strip()
            if clean_sport:
                mass.append(clean_sport)

results = []

for _ in range(3):        
    max_popular_sport = ""
    popularity = -1
    
    for sport in set(mass):
        count = mass.count(sport)
        if count > popularity:
            popularity = count
            max_popular_sport = sport
    
    results.append((max_popular_sport, popularity))
    mass = [sport for sport in mass if sport != max_popular_sport]

for i, (sport, count) in enumerate(results, 1):
    print(f"{sport}: {count}")