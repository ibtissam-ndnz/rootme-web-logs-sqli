def analyze_logs(filename):
    with open(filename, "r") as f:
        lines = f.readlines()

    seconds = []
    for line in lines:
        try:
            # Extrait la partie heure/minute/seconde du log (selon le format Apache/Nginx standard)
            # Exemple de format : [18/Jun/2015:12:12:54 +0200]
            timestamp_str = line.split("[")[1].split("]")[0]
            sec = int(timestamp_str.split(":")[-1])
            seconds.append(sec)
        except (IndexError, ValueError):
            continue

    # Calcul des deltas (différence de temps entre deux requêtes consécutives)
    deltas = []
    for i in range(len(seconds) - 1):
        diff = seconds[i+1] - seconds[i]
        if diff < 0:
            diff += 60  # Gère le passage à la minute suivante (ex: 59 -> 01)
        deltas.append(diff)

    # Traduction des deltas en morceaux binaires basés sur les sleep()
    # sleep(0) -> 0, sleep(2) -> 2, sleep(4) -> 4, sleep(6) -> 6
    binary_blocks = ""
    for d in deltas:
        if d == 0:
            binary_blocks += "00"
        elif d == 2:
            binary_blocks += "01"
        elif d == 4:
            binary_blocks += "10"
        elif d == 6:
            binary_blocks += "11"
        else:
            binary_blocks += "00" # Valeur par défaut si bruit réseau

    print("Séquence binaire générée :", binary_blocks)

if __name__ == "__main__":
    analyze_logs("log.txt") #fichier des logs: log.txt 