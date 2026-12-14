import math
import sand3d as s3d


def part_c_assembly():
    part_c = part_c_body()
    sliding_carriage = crosshead(part_c, "sliding_carriage", x=-209.17, y=-8.98, z=6.36, rx=-90)
    pivoting_carriage = swing_link(part_c, "pivoting_carriage", x=-209.17, y=5.17, z=256.36, rx=-90)
    return s3d.assembly("part_c_assembly", part_c, sliding_carriage, pivoting_carriage)


def crosshead(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-183.4, 144.4))
    return carriage


def swing_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(pivoting_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-190.7, 137.1))
    s3d.joint(f"{name}_spin", carriage, frame, kind="continuous")
    return carriage


def part_c_body():
    p1 = s3d.transform(part_b("part_b"), x=-209.17, y=186.02, z=131.36, rx=90)
    p2 = s3d.transform(
        three_arm_corner_fitting("three_arm_corner_fitting"), x=-197.1, y=174.94, z=244.43, rx=180, rz=-90
    )
    p3 = s3d.transform(three_way_hub("three_way_hub"), x=-197.25, y=174.09, z=18.28, ry=90)
    p4 = s3d.transform(gold_elbow_fitting("gold_elbow_fitting_2"), x=198.95, y=186.02, z=18.39)
    p5 = s3d.transform(part_i("part_i_1"), x=-209.17, y=-8.98, z=6.36)
    p6 = s3d.transform(teal_elbow_fitting("teal_elbow_fitting_2"), x=200.21, y=186.02, z=97.48, ry=-90)
    p7 = s3d.transform(short_link_rod("short_link_rod_2"), x=210.87, y=186.02, z=56.47, rx=90)
    p8 = s3d.transform(part_j("part_j_2"), x=2.26, y=186.02, z=179.4, rx=20, rz=90)
    p9 = s3d.transform(part_i("part_i_2"), x=-209.17, y=5.17, z=256.36)
    p10 = s3d.transform(part_a("part_a_2"), x=0.87, y=186.02, z=6.47, rz=90)
    return s3d.group("part_c_body", p1, p2, p3, p4, p5, p6, p7, p8, p9, p10)


def sliding_carriage_body(name):
    pieces = [
        s3d.transform(part_a(f"{name}_part_a"), x=210, z=28.48, rz=90),
        s3d.transform(teal_elbow_fitting(f"{name}_teal_elbow_fitting"), x=409.34, y=-91.01, z=28.48, rx=90, rz=-90),
        s3d.transform(gold_elbow_fitting(f"{name}_gold_elbow_fitting"), x=408.07, y=-11.93, z=28.48, rx=90),
        s3d.transform(short_link_rod(f"{name}_short_link_rod"), x=420, y=-50, z=28.48),
        s3d.transform(sliding_elbow_bracket(f"{name}_sliding_elbow_bracket"), x=11.92, z=28.48, ry=90),
    ]
    return s3d.group(name, *pieces)


def pivoting_carriage_body(name):
    pieces = [
        s3d.transform(sliding_elbow_bracket(f"{name}_sliding_elbow_bracket"), x=11.21, y=4.08, z=21.61, ry=90, rz=20),
        s3d.transform(part_j(f"{name}_part_j"), x=211.43, y=76.95, z=21.61, rz=-70),
    ]
    return s3d.group(name, *pieces)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def part_a(name):
    return tube(name, 8, 400, 5)


def part_b(name):
    return tube(name, 8, 230, 5)


def part_i(name):
    return tube(name, 8, 370, 5)


def part_j(name):
    return tube(name, 8, 430, 5)


def short_link_rod(name):
    return tube(name, 8, 80, 5)


def three_arm_corner_fitting(name, w=37.95, d=36.56, h=36.26, bore=8.3, flats=12.3, reach=30, tilt=20, radius=3.85):
    half = flats / 2
    cx = w / 2 - reach - 0.055
    cy = d / 2 - half - 0.06
    cz = h / 2 - reach - 0.06
    body = make_elbow(name, half, reach, radius)
    body = s3d.at(body, x=cx, y=cy, z=cz, rx=90)
    profile = s3d.rect(flats, flats, chamfer=half / 2)
    branch = s3d.at(s3d.extrude("inclined arm", profile, reach), x=cx, y=cy, z=cz, rx=90 - tilt)
    body = s3d.join(body, branch)
    s3d.hole(body, bore, depth=reach - half, on=s3d.Frame((cx, cy, cz + reach)))
    s3d.hole(body, bore, depth=reach + bore / 2, on=s3d.Frame((cx + reach, cy, cz), normal=(1, 0, 0)))
    s3d.hole(body, bore, depth=reach - half, on=s3d.Frame((cx, cy, cz)).turn(rx=90 - tilt).offset(reach))
    return body


def make_elbow(name, half, reach, radius):
    profile = s3d.poly(
        [
            (-half, -half / 2),
            (-half / 2, -half),
            (reach + half, -half),
            (reach + half, half),
            (half + radius, half),
            s3d.arc(center=(half + radius, half + radius), r=radius, start=270, end=180),
            (half, reach + half),
            (-half, reach + half),
        ]
    )
    ob = s3d.extrude(name, profile, 2 * half, both=True)
    s3d.chamfer(ob, half / 2, edges="top bottom")
    ob = s3d.split(ob, s3d.Frame((reach, 0, 0), normal=(-1, 0, 0)))
    return s3d.split(ob, s3d.Frame((0, reach, 0), normal=(0, -1, 0)))


def teal_elbow_fitting(name, w=42.02, depth=12.3, h=33.63, bore_d=8.3, bend_r=10, leg=20, turn=70, corner=3, overlap=5):
    cx = -w / 2 + leg
    cz = -h / 2 + depth / 2 + bend_r
    theta = math.radians(turn)
    end = (cx + bend_r * math.sin(theta), 0, cz - bend_r * math.cos(theta))
    profile = s3d.rect(depth, depth, chamfer=corner)
    left = s3d.at(s3d.extrude(name, profile, leg), ry=90, x=cx - leg, z=cz - bend_r)
    upper = s3d.at(s3d.extrude("upper", profile, leg), ry=90 - turn, x=end[0], z=end[2])
    elbow = s3d.at(elbow_bend("bend", depth, bend_r, turn, corner, overlap), x=cx, z=cz)
    ob = s3d.join(left, upper, elbow)
    s3d.hole(ob, bore_d, on=s3d.Frame((cx - leg, 0, cz - bend_r), (-1, 0, 0)), depth=leg)
    s3d.hole(ob, bore_d, on=s3d.Frame(end, (math.cos(theta), 0, math.sin(theta))).move(z=leg), depth=leg)
    passage = s3d.at(bent_passage("passage", bend_r, bore_d, turn, overlap), x=cx, z=cz)
    return s3d.cut(ob, passage)


def elbow_bend(name, depth, radius, turn, corner, overlap):
    a = depth / 2
    p = s3d.poly(
        [
            (radius - a, -a + corner),
            (radius - a + corner, -a),
            (radius + a - corner, -a),
            (radius + a, -a + corner),
            (radius + a, a - corner),
            (radius + a - corner, a),
            (radius - a + corner, a),
            (radius - a, a - corner),
        ]
    )
    return s3d.at(s3d.revolve(name, p, angle=turn + 2 * overlap), rx=90, ry=90 + overlap)


def bent_passage(name, radius, diameter, turn, overlap):
    p = s3d.poly([s3d.arc(center=(radius, 0), r=diameter / 2, start=0, end=360)])
    return s3d.at(s3d.revolve(name, p, angle=turn + 2 * overlap), rx=90, ry=90 + overlap)


def three_way_hub(name, size=36.15, width=12.3, corner=3, bore=8.3, depth=20, bend=10, overlap=0.02):
    half = size / 2
    axis = half - width / 2
    centre = axis - bend
    profile = s3d.rect(width, width, chamfer=corner)
    stem = s3d.at(s3d.extrude(name, profile, depth + overlap), x=axis, y=axis, z=half - depth - overlap)
    arm = s3d.at(s3d.extrude("arm", profile, depth + overlap), ry=90, x=-half, y=axis, z=-axis)
    twin = s3d.at(s3d.extrude("twin", profile, depth + overlap), rx=-90, x=axis, y=-half, z=-axis)
    hub = s3d.join(stem, arm, twin)
    elbow = s3d.revolve("elbow", elbow_profile(width, corner, bend), angle=90)
    void = s3d.revolve("bent_bore", s3d.poly([s3d.arc(center=(bend, 0), r=bore / 2, start=0, end=360)]), angle=90)
    elbow = s3d.cut(elbow, void)
    xy = s3d.at(s3d.copy(elbow), x=centre, y=centre, z=-axis)
    xz = s3d.at(s3d.copy(elbow), rx=-90, x=centre, y=axis, z=-centre)
    yz = s3d.at(elbow, rx=-90, rz=90, x=axis, y=centre, z=-centre)
    hub = s3d.join(hub, xy, xz, yz)
    return drill_ends(hub, bore, depth + overlap, axis, half)


def elbow_profile(width, corner, bend):
    r = width / 2
    return s3d.poly(
        [
            (bend - r, -r + corner),
            (bend - r + corner, -r),
            (bend + r - corner, -r),
            (bend + r, -r + corner),
            (bend + r, r - corner),
            (bend + r - corner, r),
            (bend - r + corner, r),
            (bend - r, r - corner),
        ]
    )


def drill_ends(hub, bore, depth, axis, half):
    for frame in (
        s3d.Frame((axis, axis, half)),
        s3d.Frame((-half, axis, -axis), normal=(-1, 0, 0)),
        s3d.Frame((axis, -half, -axis), normal=(0, -1, 0)),
    ):
        hub = s3d.hole(hub, bore, depth=depth, on=frame)
    return hub


def gold_elbow_fitting(name, width=36.15, depth=12.3, leg=20, bend_radius=10, bore=8.3, bevel=3):
    centre = leg - width / 2
    upright = s3d.at(straight_leg(name, depth, leg, bore, bevel), x=centre + bend_radius, z=-centre)
    horizontal = s3d.at(
        straight_leg("horizontal", depth, leg, bore, bevel), ry=90, x=-width / 2, z=-centre - bend_radius
    )
    elbow = s3d.at(bent_leg("bend", depth, bend_radius, bore, bevel), rx=-90, x=centre, z=-centre)
    return s3d.join(upright, horizontal, elbow)


def straight_leg(name, depth, length, bore, bevel):
    solid = s3d.extrude(name, s3d.rect(depth, depth, chamfer=bevel), length)
    return s3d.hole(solid, bore)


def bent_leg(name, depth, radius, bore, bevel):
    half = depth / 2
    profile = s3d.poly(
        [
            (radius - half, -half + bevel),
            (radius - half + bevel, -half),
            (radius + half - bevel, -half),
            (radius + half, -half + bevel),
            (radius + half, half - bevel),
            (radius + half - bevel, half),
            (radius - half + bevel, half),
            (radius - half, half - bevel),
        ]
    )
    solid = s3d.revolve(name, profile, angle=90)
    passage = s3d.poly([s3d.arc(center=(radius, 0), r=bore / 2, start=0, end=360)])
    return s3d.cut(solid, s3d.revolve("curved passage", passage, angle=90))


def sliding_elbow_bracket(name, length=60, width=12.3, height=36.15, bore=8.3, root_d=7.7, bevel=3):
    bottom = -height / 2
    base_z = bottom + width / 2
    rail_top = bottom + width
    half = width / 2
    root = root_d / 2
    top = height / 2
    profile = s3d.poly(
        [
            (-length / 2 - bevel, bottom),
            (length / 2 + bevel, bottom),
            (length / 2 + bevel, rail_top),
            (half + root, rail_top),
            s3d.arc(center=(half + root, rail_top + root), r=root, start=270, end=180),
            (half, top + bevel),
            (-half, top + bevel),
            (-half, rail_top + root),
            s3d.arc(center=(-half - root, rail_top + root), r=root, start=0, end=-90),
            (-length / 2 - bevel, rail_top),
        ]
    )
    body = s3d.extrude(name, profile, width, both=True)
    body = s3d.chamfer(body, bevel, edges="top bottom")
    body = s3d.at(body, rx=90)
    trim = s3d.extrude("limits", s3d.rect(length, width), height, both=True)
    body = s3d.intersect(body, trim)
    return drill_passages(body, length, top, base_z, bore, height - width)


def drill_passages(body, length, top, base_z, bore, depth):
    body = s3d.hole(body, bore, on=s3d.Frame((length / 2, 0, base_z), normal=(1, 0, 0)), depth=length)
    return s3d.hole(body, bore, on=s3d.Frame((0, 0, top)), depth=depth)
