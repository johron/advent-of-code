from functools import cmp_to_key

input_str = "obovrbrrorbybvborbybobrrbyoryyorbboyrybyyryvbyvoryyboyrbrvoobyrbroryoyobvvyooybbyvorvryvroororoooobbyvyryvboryyvbyvvorrbbryobooovvvyrvbobryyvbrobrrybbryrovbvoorooyrrborbrobrrbyvrryyrooborvrvrvrrrbryroybbrybyorbvyrrrybybrroyborryoyrboobbyybbyyvooryrrbvvborybyrororovyvvroyboybvovovvbrvvvoybbrrryoryrbyrbroboyorboyvvyrvbrvyrorryoovyrbrrobrrooobybbbbbbyoyorryrrovbyybbbyroobbyryroorvbvrrbboyyyrvbobybvybyyrrorbyyyyboyyybvryvoobvybovobrrrovbovrvoyrvvbyobbyorbbrybbyryyvovobororyrvyrrroyyvbyyorrrrrbyyryyoovvrrovobovoyyrobboyobybvryybyybyrbovooyyvrrrbrrybooybrvyyoryyoroyybvyvorvvbyyoyvovbbyrvbovrbyvoyrvbvvooyoryyrrbbbyobovrvvyoyrrbyyrvvbybvyobovbyyvorobrybbrorrbbbrvorvoyyybryrrrrbrobyyyrbbryvvobbbvybvvbrrbbrrrorrvyrbbrrbrrrbvbvbrbbbyvrorvoyovroyyryyvbbyybvoyybbyrobyobrbvbyybyyryrvbyrbrbrbyorybyyorryybrrbrbvyyvbbvyybvyoobyrvbovborbbyoybrrvyyvbyvrborvrbbbryvyryyoyvrvyrvyyrrybrorovovbvvvobooyvrvbyyoyrybrrobbvybvvvbryobboyrbrbyoyvvvboybrbrbbobybyyrbroyvbyvovrvbvbooovovbryobovrrryoryrybrybbvrvyrbvybrbrobobbyovrbbrrbbbryyorrbbvbyyorvvrrbbbborbovvrovvorooorro"
instrs = list(input_str)

waypoints = ["r", "o", "y", "g", "b", "v"]
current = "r"
length = 0


def dist(current, waypoint):
    current_i = waypoints.index(current)
    waypoint_i = waypoints.index(waypoint)

    if current == waypoint:
        return 6

    return (waypoint_i - current_i) % 6


counts = []
for wp in waypoints:
    counts.append((wp, instrs.count(wp), dist(current, wp)))


def compare(a, b):
    if a[2] < b[2]:
        return -1
    elif a[2] > b[2]:
        return 1
    else:
        return 0


sorted_wps = sorted(counts, key=cmp_to_key(compare))
sorted_wps.reverse()
print(sorted_wps)

new_instrs = []
for wp, count, _ in sorted_wps:
    new_instrs += list(wp * count)

print(new_instrs)

for instr in new_instrs:
    length += dist(current, instr)
    current = instr

print(length)
