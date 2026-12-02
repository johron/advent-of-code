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


for instr in instrs:
    length += dist(current, instr)
    current = instr

print(length)
