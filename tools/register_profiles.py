"""Register mod profiles in explicit local system.ltx lists."""
import argparse
import re
from pathlib import Path

def register(data):
    sections = list(re.finditer(rb'(?m)^[ \t]*\[([^\]\r\n]+)\][^\r\n]*', data))
    targets = [i for i,m in enumerate(sections) if m.group(1).strip().lower() == b'profiles']
    if len(targets) != 1:
        raise ValueError("Expected one explicit profiles section")
    i = targets[0]
    start = sections[i].end()
    end = sections[i+1].start() if i+1 < len(sections) else len(data)
    section = data[start:end]
    for key, entry in [(b'files', b'pod_character_profiles'), (b'specific_characters_files', b'pod_specific_characters')]:
        pattern = rb'(?m)^([ \t]*' + key + rb'[ \t]*=[ \t]*)([^;\r\n]*)'
        matches = list(re.finditer(pattern, section))
        if len(matches) != 1:
            raise ValueError("Missing or ambiguous profile list: " + key.decode())
        m = matches[0]
        value = m.group(2).rstrip()
        if entry not in [v.strip().lower() for v in value.split(b',')]:
            replacement = m.group(1) + value + (b', ' if value else b'') + entry + m.group(2)[len(value):]
            section = section[:m.start()] + replacement + section[m.end():]
    return data[:start] + section + data[end:]

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("system_ltx", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    original = args.system_ltx.read_bytes()
    updated = register(original)
    if updated == original:
        print("Already registered")
    elif args.apply:
        with args.system_ltx.with_suffix(".ltx.profiles.bak").open("xb") as backup:
            backup.write(original)
        args.system_ltx.write_bytes(updated)
        print("Profiles registered")
    else:
        print("Dry run: profile registration possible")
