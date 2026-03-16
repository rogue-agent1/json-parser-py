class JSONParser:
    def __init__(s, text): s.text=text;s.pos=0
    def parse(s): s._ws();return s._value()
    def _ws(s):
        while s.pos<len(s.text) and s.text[s.pos] in " \t\n\r": s.pos+=1
    def _value(s):
        s._ws()
        if s.pos>=len(s.text): return None
        c=s.text[s.pos]
        if c=="{": return s._object()
        if c=="[": return s._array()
        if c=='"': return s._string()
        if c in "-0123456789": return s._number()
        if s.text[s.pos:s.pos+4]=="true": s.pos+=4;return True
        if s.text[s.pos:s.pos+5]=="false": s.pos+=5;return False
        if s.text[s.pos:s.pos+4]=="null": s.pos+=4;return None
        raise ValueError(f"Unexpected: {c}")
    def _string(s):
        s.pos+=1;result=""
        while s.pos<len(s.text):
            c=s.text[s.pos];s.pos+=1
            if c=='"': return result
            if c=='\\':
                nc=s.text[s.pos];s.pos+=1
                esc={"n":"\n","t":"\t","r":"\r","\\":"\\",'"':'"'}
                result+=esc.get(nc,nc)
            else: result+=c
        return result
    def _number(s):
        start=s.pos
        if s.text[s.pos]=="-": s.pos+=1
        while s.pos<len(s.text) and s.text[s.pos].isdigit(): s.pos+=1
        if s.pos<len(s.text) and s.text[s.pos]==".": s.pos+=1
        while s.pos<len(s.text) and s.text[s.pos].isdigit(): s.pos+=1
        num=s.text[start:s.pos]
        return float(num) if "." in num else int(num)
    def _array(s):
        s.pos+=1;result=[];s._ws()
        if s.pos<len(s.text) and s.text[s.pos]=="]": s.pos+=1;return result
        result.append(s._value())
        while s.pos<len(s.text):
            s._ws()
            if s.text[s.pos]=="]": s.pos+=1;return result
            s.pos+=1;result.append(s._value())
        return result
    def _object(s):
        s.pos+=1;result={};s._ws()
        if s.pos<len(s.text) and s.text[s.pos]=="}": s.pos+=1;return result
        key=s._string();s._ws();s.pos+=1;result[key]=s._value()
        while s.pos<len(s.text):
            s._ws()
            if s.text[s.pos]=="}": s.pos+=1;return result
            s.pos+=1;s._ws();key=s._string();s._ws();s.pos+=1;result[key]=s._value()
        return result
def demo():
    tests=['{"name": "test", "values": [1, 2.5, true, null]}','[1, [2, [3]]]','42','"hello"']
    for t in tests:
        result=JSONParser(t).parse();print(f"{t[:40]:40s} => {result}")
if __name__ == "__main__": demo()
