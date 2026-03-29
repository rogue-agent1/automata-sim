import argparse, json

def run_dfa(dfa, input_str):
    state = dfa["start"]
    path = [state]
    for c in input_str:
        key = f"{state},{c}"
        if key in dfa["transitions"]:
            state = dfa["transitions"][key]
            path.append(state)
        else:
            return False, path
    return state in dfa["accept"], path

def run_nfa(nfa, input_str):
    states = {nfa["start"]}
    # Epsilon closure
    def eps_close(ss):
        stack = list(ss); result = set(ss)
        while stack:
            s = stack.pop()
            for ns in nfa["transitions"].get(f"{s},", []):
                if ns not in result: result.add(ns); stack.append(ns)
        return result
    states = eps_close(states)
    for c in input_str:
        next_states = set()
        for s in states:
            key = f"{s},{c}"
            if key in nfa["transitions"]:
                for ns in nfa["transitions"][key]:
                    next_states.add(ns)
        states = eps_close(next_states)
    return bool(states & set(nfa["accept"])), states

def main():
    p = argparse.ArgumentParser(description="Automaton simulator")
    p.add_argument("file", help="JSON automaton definition")
    p.add_argument("input", help="Input string")
    p.add_argument("--trace", action="store_true")
    args = p.parse_args()
    auto = json.load(open(args.file))
    kind = auto.get("type", "dfa")
    if kind == "dfa":
        accepted, path = run_dfa(auto, args.input)
        print(f"{'Accepted' if accepted else 'Rejected'}")
        if args.trace: print(f"Path: {' → '.join(path)}")
    else:
        accepted, final = run_nfa(auto, args.input)
        print(f"{'Accepted' if accepted else 'Rejected'}")
        if args.trace: print(f"Final states: {final}")

if __name__ == "__main__":
    main()
