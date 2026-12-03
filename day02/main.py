pattern: str = "roygbv"


def execute_program(program: str) -> int:
    full_pattern = pattern

    position: int = 0
    travelled: int = 0
    ip: int = 0  # instruction pointer
    while ip < len(program):
        instruction = program[ip]  # character to find

        if full_pattern[position] == instruction:
            position += 1
            travelled += 1

            if position >= len(full_pattern):
                full_pattern = f"{full_pattern}{pattern}"
            continue

        while full_pattern[position] != instruction:
            position += 1
            travelled += 1

            if position >= len(full_pattern):
                full_pattern = f"{full_pattern}{pattern}"

        ip += 1

    return travelled


def optimize_program(program: str) -> str:
    return program


PUZZLE_INPUT: str = "ooybrovvorvbvrvbobbybovorvyvvbbrrbboobovvvyvbvvvvvyovyoboboyoobobvovyrrybvvobvyvvobryovyvyooovyybvooyyobyorvvvvovoyvvbboyyoobrvrvobryrvooooyvroyoryvbbobbryvrbvbvvovroboyyyrbyoovrvvvyovbyvvobovbvbvrovorbrvyovovybyvvyovvbvrbbybvoovooobvyvbvoovroyvbvbrvvorbyovrbyvbyyvborrooboovyyyybyvvyovvovoorooyovvbbyyvyyvvrvbbvvbyyyryvyoyvvvvyvbvvyorrovvvyovovbyroobvryovvbbvovoobvrvvobbbroyvvooyrovyyvobbboovbovvyobvrovvbvbvbvovoborybybobvyboyryrovrovboovbvybvvbvovobvyyyovrvvboboyyvvrorbrbbrrovvyvyyroyrrvovrbvyvoooovyboovryvvoybrvvobbvobyoooobbbvrobvyyyvvvvyvvyybvoyoyovorooovovrvyvbvvvoyrooovbboyovryrvboyvvbrbvovbyyoyovvyvvyobvvyovyvvvvbvvyrovvobyvobrbvrvbyybbyvyvovyyyorvbovyyvbvoroyorbboyrobvroyovvyyrovvovorvvyvoyoovovvybobovrvvovorborvvryrbvvryyvvvrybybvoyvyovybyvyrboyyvrrbvvrovvorvrvybbbyvobbrovvvvvrvvbvrboyryryoovrovyooybyorrooorovyyvbvyobovyvovvoooyoyvvvvobvvvvvvobvyybbbyvyyyvoovvyyvbbrbybbvoyvrooobvorbooobrvvorbvbovroyvrvvbvvbvbrr"


def main():
    t = execute_program(PUZZLE_INPUT)
    print(t)


if __name__ == "__main__":
    main()
