"""Konservative Kandidaten mit Originalbeleg. Keine Zulässigkeitsurteile."""
import re

TIRE = re.compile(r'(?<!\d)\d{3}\s*/\s*\d{2}\s*[RZ]{1,2}\s*\d{2}C?', re.I)
CODE = re.compile(r'^\s*((?:\d{2,3}[A-Z]?|[A-Z]{1,3}\d{1,3}[a-z]?))\)?(?:\s{2,}|\)\s+)(?=[A-ZÄÖÜ])')
APPROVAL = re.compile(r'e\d{1,2}\s*\*\s*\d{2,4}/\d+(?:/\d+)?\s*\*\s*\d+\s*\*\s*(?:\d+|\.\.)', re.I)
HEADINGS = [
 ('mixed_tires', r'Vorderachse\s+Hinterachse|Reifenkombinationen'),
 ('fasteners', r'^\s*(?:Befestigungsmittel|Radbefestigung|Befestigungsteile)\b'),
 ('wheel_data', r'^\s*(?:Raddaten|Technische Daten|Ausführung\s+Kennzeichnung)\b'),
 ('general_notes', r'^\s*(?:Allgemeine Hinweise|Allgemeine Auflagen)\b'),
 ('conditions', r'^\s*(?:Auflagen und Hinweise|Auflagenverzeichnis|Hinweise zu den)\b'),
 ('tests', r'^\s*Prüfungen\b'),
 ('vehicle_table', r'Fahrzeugtyp\s+Betriebserlaubnis|Handelsbezeichnung\s+kW|Motorleistung\s+Handelsbezeichnungen'),
]


def section(text, previous='unknown'):
    for kind, pattern in HEADINGS:
        if re.search(pattern, text, re.I):
            return kind
    return previous


def family(text):
    result = []
    for name, pattern in [('A',r'Fahrzeugtyp\s+Betriebserlaubnis\s+kW\s+Reifen'),
            ('B',r'Handelsbezeichnung\s+kW(?:[-\s]*Bereich)?-?\s+Reifen'),
            ('C',r'Motorleistung\s+Handelsbezeichnungen\s+zulässige Reifengrößen')]:
        if re.search(pattern, text):
            result.append(name)
    return result


def power_value(text):
    """Explicit labels only. A discrete list is never widened into an interval."""
    m = re.search(r'(?:Leistung|kW(?:-Bereich)?)\s*:?\s*(\d+(?:[.,]\d+)?(?:\s*(?:,\s+|;\s*)\d+(?:[.,]\d+)?)+)\s*(?:kW)?\b', text)
    if m:
        return {'kind':'set','values':[float(x.replace(',','.')) for x in re.split(r',\s+|;\s*',m.group(1))], 'unit':'kW'}
    m = re.search(r'(?:Leistung|kW(?:-Bereich)?)\s*:?\s*(\d+)\s*(?:-|bis)\s*(\d+)\b', text)
    if m:
        return {'kind':'interval','min':int(m[1]),'max':int(m[2]),'unit':'kW'}
    return None


def extract_line(text, kind):
    out = []
    def add(name, value, quote=None):
        out.append((name,value,quote or text))
    power = power_value(text)
    if power:
        add('power_expression', power)
    for m in re.finditer(r'(?P<op>\bab\b|\bnur bis\b|\bbis\b)\s+(?P<a>'+APPROVAL.pattern+')',text,re.I):
        add('approval_window', {'operator':m['op'].lower(),'approval':re.sub(r'\s+','',m['a']),
            'scope':'unresolved'}, m.group())
    if re.search(r'Anzug(?:s)?moment',text,re.I):
        for m in re.finditer(r'(?<!\d)(\d{2,3}(?:[.,]\d+)?)\s*Nm\b',text):
            add('torque',{'value':float(m[1].replace(',','.')),'unit':'Nm','scope':'unresolved'})
    m = re.search(r'(?:Nachziehen|nachzuziehen|nachgezogen).*?\b(\d+)\s*km\b',text,re.I)
    if m:
        add('retighten_distance',{'value':int(m[1]),'unit':'km','scope':'unresolved'})
    for phrase, axis in [(r'nur\s+(?:an|auf)\s+der\s+Hinterachse',2),
                          (r'nur\s+(?:an|auf)\s+der\s+Vorderachse',1)]:
        if re.search(phrase,text,re.I):
            add('mounting_axis',{'only_axis':axis,'scope':'unresolved'})
    if kind == 'mixed_tires' and len(TIRE.findall(text)) >= 2:
        tires = [re.sub(r'\s+','',x).upper() for x in TIRE.findall(text)]
        add('mixed_tire_row',{'front_candidate':tires[0],'rear_candidates':tires[1:],
            'condition_code':'unresolved','qualifiers':'must_resolve','axis_assignment':'unverified'})
    if re.search(r'nicht\s+(?:in\s+(?:Verbindung|Kombination)|zulässig)|ausgenommen|bei\s+geändert',text,re.I):
        add('conditional_statement',{'interpretation':'unresolved','requires_context':True})
    m = CODE.match(text)
    if m:
        add('condition_definition_start',{'code':m[1],'namespace':'unresolved','continuation':'unresolved'})
    for name, pattern, unit in [
        ('offset',r'(?:Einpresstiefe|Einpreßtiefe|ET)\s*:?\s*(-?\d+(?:[.,]\d+)?)\s*(?:mm)?\b','mm'),
        ('wheel_load',r'Radlast\s*:?\s*(\d+)\s*kg\b','kg'),
        ('rolling_circumference',r'Abrollumfang\s*:?\s*(\d+)\s*mm\b','mm')]:
        m = re.search(pattern,text,re.I)
        if m:
            add(name,{'value':float(m[1].replace(',','.')),'unit':unit,'scope':'unresolved'})
    # Every tire occurrence remains a separate lexical observation, not a fitment.
    for m in TIRE.finditer(text):
        add('tire_mention',{'text':m.group(),'start':m.start(),'end':m.end(),
            'meaning':'unresolved'},m.group())
    return out
