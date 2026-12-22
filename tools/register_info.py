"""Register mod info portions in a local unpacked system.ltx, preserving bytes."""
import argparse
import pathlib
import re

def register(data):
    sections = list(re.finditer(rb'(?m)^\s*\[([^\]\r\n]+)\][^\r\n]*', data))
    targets = [i for i, m in enumerate(sections) if m.group(1).strip().lower() == b'info_portions']
    if len(targets) != 1:
        raise ValueError("Expected exactly one [info_portions] section")
    i = targets[0]
    start = sections[i].end()
    end = sections[i+1].start() if i+1 < len(sections) else len(data)
    section = data[start:end]
    matches = list(re.finditer(rb'(?m)^([ \t]*files[ \t]*=[ \t]*)([^;\r\n]*)([^\r\n]*)', section))
    if len(matches) != 1:
        raise ValueError("Expected one explicit files entry; resolve includes manually")
    m = matches[0]
    value = m.group(2).rstrip()
    existing = [x.strip().lower() for x in value.split(b',')]
    missing = [x for x in (b'pod_info', b'pod_campaign_info') if x not in existing]
    if not missing:
        return data
    replacement = m.group(1) + value + (b', ' if value else b'') + b', '.join(missing) + m.group(2)[len(value):] + m.group(3)
    return data[:start+m.start()] + replacement + data[start+m.end():]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("system_ltx", type=pathlib.Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    original = args.system_ltx.read_bytes()
    updated = register(original)
    if updated == original:
        print("Already registered")
    elif not args.apply:
        print("Registration possible; use --apply to write with backup")
    else:
        backup = args.system_ltx.with_name(args.system_ltx.name + ".pod.bak")
        with backup.open("xb") as f:
            f.write(original)
        args.system_ltx.write_bytes(updated)
        print("Registered campaign info files; backup:", backup)

if __name__ == "__main__":
    main()
