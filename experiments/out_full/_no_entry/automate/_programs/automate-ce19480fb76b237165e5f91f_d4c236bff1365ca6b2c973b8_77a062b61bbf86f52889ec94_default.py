import sand3d as s3d


def swivel_bracket():
    pivot_post = pivot_post_body()
    swinging_bracket = bracket(pivot_post, "swinging_bracket", x=-0.01, y=-0.03, z=19.05)
    return s3d.assembly("swivel_bracket", pivot_post, swinging_bracket, swinging_bracket=swinging_bracket)


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_bracket = s3d.at(swinging_bracket_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_bracket, frame, kind="continuous")
    return swinging_bracket


def pivot_post_body():
    pivot_bushing_piece = pivot_bushing("pivot_bushing_piece")
    s3d.transform(pivot_bushing_piece, x=-0.01, y=-0.03, z=34.93)
    return s3d.group("pivot_post", pivot_bushing_piece)


def swinging_bracket_body(name):
    swinging_bracket_piece = clevis_bracket(f"{name}_piece")
    s3d.transform(swinging_bracket_piece, z=3.18)
    return s3d.group(name, swinging_bracket_piece)


def pivot_bushing(name):
    ob = s3d.extrude(name, s3d.circle(6.35), 19.05, both=True)
    s3d.hole(ob, 3.17)
    return s3d.at(ob)


def clevis_bracket(name, w=44.45, d=19.05, h=44.45, bore=3.17, pin=6.35, gap=7.62, slot_h=25.4):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = clevis_slot(body, w, gap, h, slot_h)
    body = bracket_bores(body, w, d, h, bore, pin)
    return body


def clevis_slot(body, w, gap, h, slot_h):
    tool = s3d.extrude("clevis slot", s3d.rect(w, gap), slot_h)
    return s3d.cut(body, s3d.at(tool, z=-h / 2))


def bracket_bores(body, w, d, h, bore, pin):
    s3d.hole(body, pin, on=s3d.Frame((0, 0, h / 2), normal=(0, 0, 1)))
    cheek = s3d.Frame((0, d / 2, 0), normal=(0, 1, 0))
    s3d.hole(body, pin, on=cheek)
    mounting = s3d.Frame((0, d / 2, -h / 2 + pin / 2), normal=(0, 1, 0))
    s3d.hole(body, bore, on=s3d.grid(2, 1, w - pin, on=mounting))
    return body
