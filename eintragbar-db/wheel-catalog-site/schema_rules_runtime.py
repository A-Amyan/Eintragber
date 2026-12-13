"""Explicit parsing contracts shared by Schema audit and the wheel extractor."""
import re,json
FULL_APPROVAL=re.compile(r'e\d{1,2}\*(?:KS(?:\d{2,4}(?:/\d+){1,2})?|\d{2,4}(?:/\d+){1,2})\*\d{3,5}\*(?:\.\.|\d+(?:-(?:\d+|\.\.))?)(?![\d.*]|-(?:\d|\.))',re.I)

def approvals(raw,national=False):
    # Keep source strings elsewhere. Compaction only joins wrapped approval fragments.
    compact=re.sub(r'\s+','',(raw or '').replace(chr(92)+'n',''))
    found=[];base=None;end=0
    for m in FULL_APPROVAL.finditer(compact):
        if base:
            for short in re.finditer(r'(?:^|;)(\d{3,5}\*(?:\.\.|\d+(?:-(?:\d+|\.\.))?))(?=;|$)',compact[end:m.start()]):
                found.append(base+short[1])
        found.append(m[0]);base=m[0].rsplit('*',2)[0]+'*';end=m.end()
    if base:
        for short in re.finditer(r'(?:^|;)(\d{3,5}\*(?:\.\.|\d+(?:-(?:\d+|\.\.))?))(?=;|$)',compact[end:]):
            found.append(base+short[1])
    if national:
        found.extend(re.findall(r'(?<![A-Za-z0-9])[A-Z]\d{3}(?:/\d+)?(?![A-Za-z0-9/])',(raw or '').replace(chr(92)+'n',' ')))
    return list(dict.fromkeys(found))

def norm(raw):return ' '.join((raw or '').replace(chr(92)+'n',' ').split())

def header_role(raw):
    x=norm(raw).lower()
    if re.search(r'auflagen\s+zu\s+reifen|reifenbezogen',x):return 'tire_conditions'
    if 'radgröße' in x:return 'wheel_size'
    if 'radaus' in x:return 'wheel_variant'
    if x.startswith('motorleistung') or re.match(r'^kw\b|^kw-',x):return 'power'
    if x.startswith('betriebserlaubnis'):return 'type_approval'
    if x.startswith('fahrzeugtyp') or re.match(r'^handelsbezeichnung(?!en)',x):return 'identity'
    if x.startswith('zulässige reifengrößen') or x in ('reifen','reifen/','tire size') or re.fullmatch(r'reifen/?\s+tire size',x):return 'tire'
    if x.startswith('handelsbezeichnungen'):return 'trade_name'
    if 'auflagen' in x or x=='hinweise':return 'row_conditions'
    return None

def header_decision(cells):
    roles={i:header_role(text) for i,text in enumerate(cells)}
    tyres=[i for i,role in roles.items() if role=='tire']
    if len(tyres)!=1:return dict(state='quarantine_ambiguous_tire_columns',roles=roles,reason='A vehicle table must have exactly one tyre-size column.')
    if 'power' not in roles.values() or not {'identity','trade_name'}.intersection(roles.values()):
        return dict(state='not_vehicle_header',roles=roles,reason='No complete known application-header shape.')
    text=norm(' '.join(cells))
    family='C_motorleistung' if 'Motorleistung' in text else 'B_handelsbezeichnung' if 'Handelsbezeichnung' in text else 'A_fahrzeugtyp'
    return dict(state='known',roles=roles,family=family)

def power(raw):
    text=norm(raw)
    if not text:return dict(kind='not_stated_in_source_cell',values=[])
    if not re.fullmatch(r'\d+(?:\s*,\s*\d+)*|\d+\s*(?:-|bis)\s*\d+|\d+\s*\(\s*\d+\s*\)',text):
        return dict(kind='unparsed_source_literal',values=[],literal=raw)
    numbers=[int(v) for v in re.findall(r'\d+',text)]
    kind='list' if ',' in text else 'range' if len(numbers)==2 else 'single'
    return dict(kind=kind,values=numbers,plausible=all(15<=v<=700 for v in numbers),
                ordered=kind!='range' or numbers[0]<=numbers[-1])

def missing_message(field,occurrence,messages,observed=False):
    if observed:return None
    if field=='nacharbeit':
        # Conflicting Schema sentence cannot prove absence of required bodywork.
        return 'Keine Maßangabe zugeordnet; die Auflagen dieser Zeile prüfen.'
    key='nie' if occurrence=='nie' else 'leer'
    return messages.get(field,{}).get(key)

def occurrence_metric(occurrence,present,total,rare_policy='exclude'):
    expected=occurrence in ('immer','meist') or (occurrence=='selten' and rare_policy=='include')
    return dict(present=present,total=total,denominator=total if expected else 0,
                ratio=present/total if expected and total else None,rare_policy=rare_policy)

def margin_approval(chars,decode=lambda x:x):
    # Original overprinted duplicate glyphs are collapsed only at identical positions/text.
    chosen=[];duplicates=[];seen=set()
    for g in chars:
        if g['bbox'][2]>=27 or not g['text'].strip():continue
        txt=decode(g['text']);key=(tuple(round(v,5) for v in g['bbox']),txt)
        if key in seen:duplicates.append(g['seq']);continue
        seen.add(key);chosen.append(dict(g,decoded=txt))
    chosen.sort(key=lambda g:(-g['bbox'][1],g['bbox'][0],g['seq']))
    text=''.join(g['decoded'] for g in chosen)
    match=re.fullmatch(r'§22(\d{5})\*(\d+)',text)
    if not match:return None
    return dict(approval=match[1],supplement=match[2],literal=text,
                bbox=[min(g['bbox'][0] for g in chosen),min(g['bbox'][1] for g in chosen),
                      max(g['bbox'][2] for g in chosen),max(g['bbox'][3] for g in chosen)],
                glyph_ids=[g['seq'] for g in chosen],duplicate_overprint_ids=duplicates,
                method='original_vertical_glyphs_exact_position_overprint_dedup')

def identity_consistency(heads,feet):
    if not heads or not feet:return 'not_evaluable_both_identifiers_not_stated'
    return 'match' if set(heads)==set(feet) else 'conflict'

def source_admission(text,markers,features,heads=(),feet=()):
    own=[pattern for pattern in markers if re.search(pattern,text,re.I)]
    present={key:bool(re.search(pattern,text,re.I)) for key,pattern in features.items()}
    identity=identity_consistency(heads,feet)
    reject=bool(own) or not any(present.values()) or identity=='conflict'
    return dict(rejected=reject,markers=own,features=present,missing_features=[k for k,v in present.items() if not v],
                identity=identity,state='rejected' if reject else 'accepted_source_shape_not_authentication')

def classifier_guard(text,has_vehicle_header,has_wheel_data,has_variant_table):
    if 'Verwendungsbereichsgutachten zu entnehmen' in text:return 'pure_abe_no_fitment_rows'
    if has_vehicle_header:return 'application_annex'
    if has_wheel_data or has_variant_table:return 'general_part_no_fitment_rows'
    return 'unknown_quarantine_no_import'


def manufacturing_date(literal):
    """No invented century or 18th month; retain unresolved printed formats."""
    text=str(literal).strip()
    m=re.fullmatch(r'(\d{1,2})/(\d{2,4})',text)
    v=dict(literal=literal)
    if not m:
        return dict(v,state='unparsed_printed_date')
    first=int(m[1]);year=m[2]
    v.update(year_as_printed=year,full_year=int(year) if len(year)==4 else None)
    if 1<=first<=12:
        v.update(month=first,state='month_year_tokens_century_not_inferred' if len(year)==2 else 'explicit_month_full_year')
    else:
        v.update(month=None,first_token=first,state='printed_format_unresolved_not_calendar_month',
                 reason='First printed token exceeds 12; source does not establish week/year or another date convention. Do not infer.')
    return v

def namespace_contract(family,codes,verified_issuer_namespace=None):
    """Code spelling never selects or overrides a semantic namespace."""
    expected={'A_fahrzeugtyp':'NUMERISCH','B_handelsbezeichnung':'ALPHA_RHEINLAND',
              'C_motorleistung':'ALPHA_RA'}.get(family)
    seen=set(codes);forms=set()
    if any(re.fullmatch(r'\d{1,2}|\*',c) for c in seen):forms.add('local_numbered')
    if any(re.fullmatch(r'\d{3}|\d{2}[A-Z]|\d[A-Z]{2}',c) for c in seen):forms.add('numeric_alphanumeric')
    if any(re.fullmatch(r'[A-Z]{1,3}\d{1,3}[a-z]?|0[A-Z]\d',c) for c in seen):forms.add('alpha_letter_number')
    if expected is None:return dict(namespace=None,code_forms=sorted(forms),state='unknown_family_namespace_quarantine')
    if family=='A_fahrzeugtyp' and forms=={'local_numbered'}:expected='DOCUMENT_LOCAL_NUMBERED'
    # This optional input requires an independently reviewed annex-issuer
    # context. A laboratory merely cited for another test is not that context.
    if verified_issuer_namespace and verified_issuer_namespace!=expected:
        return dict(namespace=None,expected_namespace=expected,code_forms=sorted(forms),
                    state='verified_issuer_namespace_conflict_requires_review')
    return dict(namespace=expected,code_forms=sorted(forms),
                state='layout_namespace_local_definition_meaning_separate' if seen else 'local_definition_review_pending')
