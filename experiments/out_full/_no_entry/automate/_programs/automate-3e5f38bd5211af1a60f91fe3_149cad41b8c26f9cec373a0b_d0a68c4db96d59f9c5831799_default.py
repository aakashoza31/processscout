import sand3d as s3d


def rotary_bearing_mount():
    mounting_structure = mounting_structure_body()
    rotating_collar = collar(mounting_structure, "rotating_collar", x=-11.4, y=5, z=268, rx=-90, ry=-89.65)
    sliding_sleeve = sleeve(mounting_structure, "sliding_sleeve", x=-11.4, z=268, rx=-90)
    return s3d.assembly("rotary_bearing_mount", mounting_structure, rotating_collar, sliding_sleeve)


def collar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_collar = s3d.at(rotating_collar_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_collar, frame, kind="continuous")
    return rotating_collar


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_sleeve = s3d.at(sliding_sleeve_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_sleeve, frame, kind="prismatic", range=(-15, 15))
    s3d.joint(f"{name}_spin", sliding_sleeve, frame, kind="continuous")
    return sliding_sleeve


def mounting_structure_body():
    support_bracket_piece = s3d.transform(
        support_bracket("mounting_structure_support_bracket"), x=260.92, y=5, z=272.87, rx=180, ry=89.65, rz=180
    )
    mounting_flange_piece = s3d.transform(mounting_flange("mounting_structure_mounting_flange"), x=-11.4, y=0, z=268)
    return s3d.group("mounting_structure", support_bracket_piece, mounting_flange_piece)


def rotating_collar_body(name):
    rotating_collar_piece = s3d.transform(outer_collar(f"{name}_piece"), z=-5, rx=90, rz=1.64)
    return s3d.group(name, rotating_collar_piece)


def sliding_sleeve_body(name):
    sliding_sleeve_piece = s3d.transform(inner_sleeve(f"{name}_piece"), rx=90)
    return s3d.group(name, sliding_sleeve_piece)


def support_bracket(
    name, w=76.55, d=50, h=36.42, thickness=2.5, web_x=4.025, web_bottom=-14.29, slot_pitch=14, slot_top=10.21
):
    web_t = thickness * 2
    web = s3d.at(s3d.extrude(name, s3d.rect(web_t, d), h / 2 - web_bottom), x=web_x, z=web_bottom)
    foot = curved_foot(w, d, thickness, web_x, web_bottom)
    part = s3d.join(web, foot)
    return web_slot(part, web_x, web_t, slot_pitch, slot_top)


def curved_foot(w, d, t, web_x, base):
    left = -w / 2
    right = w / 2
    crest = web_x - t
    path_top = s3d.spline(
        [(left, base - t / 2), (crest, base + t), (right, base + t / 5)], tangents=((1, 0.09), (1, -0.09))
    )
    path_bottom = s3d.spline(
        [(right, base - t * 0.8), (crest, base), (left, base - t * 1.5)], tangents=((-1, 0.09), (-1, -0.09))
    )
    profile = s3d.poly([(left, base - t * 1.5), (left, base - t / 2), path_top, (right, base - t * 0.8), path_bottom])
    foot = s3d.at(s3d.extrude("curved flange", profile, d, both=True), rx=90)
    notch = s3d.at(
        s3d.extrude("trim", s3d.rect(w / 2 - web_x - t, d / 2), d, both=True), x=(w / 2 + web_x + t) / 2, y=d / 4
    )
    return s3d.cut(foot, notch)


def web_slot(part, x, diameter, pitch, top):
    frame = s3d.Frame((x + diameter / 2, 0, top - pitch / 2), normal=(1, 0, 0)).turn(rz=90)
    return s3d.pocket(part, s3d.slot(pitch + diameter, diameter), depth=diameter, on=frame)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def inner_sleeve(name, bore=230, d=254, length=100):
    return tube(name, d, length, bore)


def outer_collar(name, bore=254, d=516, length=100):
    return tube(name, d, length, bore)


def mounting_flange(name, w=536, depth=130, bore_d=200, shaft_d=230, shaft_len=110):
    t = (depth - shaft_len) / 2
    clip = w * 0.12
    plate = s3d.at(s3d.extrude(name + " plate", s3d.rect(w, w, chamfer=clip), t, both=True), rx=90, y=depth / 2 - t / 2)
    other = s3d.transform(s3d.copy(plate), mirror="y")
    sleeve = s3d.at(s3d.tube(name + " sleeve", shaft_d, bore_d, shaft_len), rx=90, y=shaft_len / 2)
    flange = s3d.join(plate, other, sleeve)
    plane = s3d.Frame(normal=(0, 1, 0))
    s3d.hole(flange, bore_d, on=plane)
    holes = s3d.ring(4, 274.63, start=45, on=plane)
    s3d.hole(flange, 20, on=holes.move(y=depth / 2 - t / 2))
    s3d.hole(flange, 20, on=holes.move(y=-(depth / 2 - t / 2)))
    return flange
