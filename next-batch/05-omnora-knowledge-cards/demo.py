def cards(lines):
    return [{"claim":line.split(":",1)[-1].strip(),"source":line.split(":",1)[0].strip()} for line in lines if ":" in line]
