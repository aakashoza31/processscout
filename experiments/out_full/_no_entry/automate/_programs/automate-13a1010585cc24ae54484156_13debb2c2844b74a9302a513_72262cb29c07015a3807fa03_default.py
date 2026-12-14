import math
import sand3d as s3d


def folding_hinge():
    fixed_support = fixed_support_body()
    swinging_leaf = hinge_leaf(fixed_support, "swinging_leaf", x=-9.52, y=4.41, z=66.87, rx=-90, ry=53.9, rz=90)
    return s3d.assembly("folding_hinge", fixed_support, swinging_leaf)


def hinge_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_leaf = s3d.at(swinging_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_leaf, frame, kind="continuous")
    return swinging_leaf


def fixed_support_body():
    hinge_link_1 = s3d.transform(hinge_link("hinge_link_1_piece"), x=-13.02, y=7.16, z=37.83, rx=-126.1, ry=0, rz=180)
    mounting_bracket_piece = s3d.transform(
        mounting_bracket("mounting_bracket_piece"), x=-0.02, y=-3.95, z=30.24, rx=126.1, ry=0, rz=0
    )
    single_knuckle_leaf_piece = s3d.transform(
        single_knuckle_leaf("single_knuckle_leaf_piece"), x=-0.02, y=16.19, z=50.71, rx=-53.9, ry=0, rz=0
    )
    hinge_link_2 = s3d.transform(hinge_link("hinge_link_2_piece"), x=12.98, y=7.16, z=37.83, rx=-126.1, ry=0, rz=180)
    return s3d.group("fixed_support", hinge_link_1, mounting_bracket_piece, single_knuckle_leaf_piece, hinge_link_2)


def swinging_leaf_body(name):
    piece = s3d.transform(double_knuckle_leaf(f"{name}_piece"), x=0.32, y=20, z=-10, rx=0, ry=90, rz=179.08)
    return s3d.group(name, piece)


def hinge_link(
    name,
    w=14,
    length=40.18,
    h=19.78,
    edge_r=0.5,
    slope=20,
    bore_d=4.5,
    recess_d=11,
    pitch=26,
    end_offset=7,
    ledge=4,
    step=9,
):
    low = -h / 2
    top = h / 2
    outline = s3d.poly(
        [
            (-length / 2, low),
            (length / 2, low),
            (length / 2, top - length * math.tan(math.radians(slope))),
            (-length / 2, top),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, w, both=True), rx=90, rz=90)
    body = s3d.fillet(body, edge_r)
    center_y = -length / 2 + end_offset + pitch / 2
    body = drill_link(body, bore_d, recess_d, pitch, center_y, low, top, ledge, step)
    return body


def drill_link(body, bore_d, recess_d, pitch, center_y, low, top, ledge, step):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, center_y, top)))
    s3d.hole(body, bore_d, on=frames)
    s3d.hole(body, recess_d, depth=top - (low + ledge + step), on=s3d.Frame((0, center_y - pitch / 2, top)))
    s3d.hole(body, recess_d, depth=top - (low + ledge), on=s3d.Frame((0, center_y + pitch / 2, top)))
    return body


def mounting_bracket(
    name, w=50, d=40, h=46, t=5, wall=6, rib=10, lip=3, corner=2, bore=4.5, scallop=13, pitch=18.38, datum=0.3296
):
    yc = -datum
    front = yc - d / 2
    back = yc + d / 2
    inner = back - wall
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner), t), y=yc)
    upright = upright_profile("upright", w, back, inner, h, lip)
    base = s3d.join(base, upright)
    brace = s3d.poly([(front, t), (inner, t), (inner, h - 2 * (wall + lip) + corner)])
    brace = s3d.at(s3d.extrude("rib", brace, rib, both=True), rx=90, rz=90)
    base = s3d.join(base, brace)
    base = mounting_holes(base, bore, pitch, yc)
    base = lower_reliefs(base, scallop, inner - 1, t, h - 2 * scallop)
    return s3d.transform(base, z=-h / 2 - datum)


def upright_profile(name, w, back, inner, h, lip):
    radius = back - inner + 2
    profile = s3d.poly(
        [
            (inner, 0),
            (back, 0),
            (back, h - radius),
            s3d.arc(center=(back - radius, h - radius), r=radius, start=0, end=90),
            (inner - lip, h),
            s3d.arc(center=(inner - lip, h - lip), r=lip, start=90, end=270),
            (inner - lip, h - 2 * lip),
            s3d.arc(center=(inner - lip, h - 3 * lip), r=lip, start=90, end=0),
            (inner, 0),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, w, both=True), rx=90, rz=90)


def mounting_holes(ob, d, pitch, y):
    return s3d.hole(ob, d, on=s3d.ring(4, pitch, start=45, on=s3d.Frame((0, y, 0))))


def lower_reliefs(ob, d, y, z, depth):
    return s3d.hole(ob, d, depth=depth, on=s3d.grid(2, 1, d * 2, on=s3d.Frame((0, y, z + depth))))


def single_knuckle_leaf(name, w=40, d=50, h=10, pin_d=4, screw_d=4.5, bevel=0.5):
    r = h / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d - h), r, both=True), y=r, z=-r / 2)
    plate = s3d.chamfer(plate, bevel)
    plate = single_knuckle_leaf_mounting_holes(plate, screw_d, w / 2 - h / 2 - pin_d / 2, r, bevel)
    knuckle = knuckle_section(w / 2, r, -d / 2 + r, d / 2, bevel)
    knuckle = pin_hole(knuckle, pin_d, -d / 2 + r, w / 2, bevel)
    return s3d.join(plate, knuckle)


def knuckle_section(length, r, cy, end_y, bevel):
    blend_y = cy + math.sqrt(3) * r
    outline = s3d.poly(
        [
            (cy, -r),
            (end_y, -r),
            (end_y, 0),
            (blend_y, 0),
            s3d.arc(center=(blend_y, r), r=r, start=270, end=210),
            s3d.arc(center=(cy, 0), r=r, start=30, end=270),
        ]
    )
    knuckle = s3d.extrude("knuckle", outline, length, both=True)
    knuckle = s3d.chamfer(knuckle, bevel, edges="top bottom")
    return s3d.at(knuckle, rx=90, rz=90)


def single_knuckle_leaf_mounting_holes(part, diameter, offset, center_y, bevel):
    radius = offset * math.sqrt(2)
    top = s3d.Frame((0, center_y, 0))
    bottom = s3d.Frame((0, center_y, -center_y), normal=(0, 0, -1))
    s3d.hole(part, diameter, on=s3d.ring(4, radius, start=45, on=top), csk=(diameter + 2 * bevel, 90))
    s3d.hole(part, diameter, on=s3d.ring(4, radius, start=45, on=bottom), csk=(diameter + 2 * bevel, 90))
    return part


def pin_hole(part, diameter, y, length, bevel):
    s3d.hole(part, diameter, on=s3d.Frame((length / 2, y, 0), normal=(1, 0, 0)), csk=(diameter + 2 * bevel, 90))
    s3d.hole(part, diameter, on=s3d.Frame((-length / 2, y, 0), normal=(-1, 0, 0)), csk=(diameter + 2 * bevel, 90))
    return part


def double_knuckle_leaf(name, w=40, h=50, t=10, hole_d=4.5, pin_d=4, bevel=0.5):
    plate_t = t / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h - t), plate_t), y=-t / 2, z=-plate_t)
    s3d.chamfer(plate, bevel)
    lug = hinge_lug(t, w / 4, bevel, pin_d)
    lug = s3d.at(lug, x=(w - t) / 2, y=h / 2 - t / 2)
    twin = s3d.transform(s3d.copy(lug), mirror="x")
    s3d.join(plate, lug, twin)
    double_knuckle_leaf_mounting_holes(plate, hole_d, plate_t, w, t, bevel)
    return plate


def hinge_lug(d, length, bevel, bore):
    r = d / 2
    root = -r * math.sqrt(3)
    profile = s3d.poly(
        [
            (root, -r),
            (0, -r),
            s3d.arc(center=(0, 0), r=r, start=270, end=510),
            s3d.arc(center=(root, r), r=r, start=-30, end=-90),
        ]
    )
    lug = s3d.extrude("knuckle", profile, length, both=True)
    s3d.chamfer(lug, bevel, edges="top bottom")
    s3d.hole(lug, bore, on=lug.face("top"), csk=(bore + 2 * bevel, 90))
    s3d.hole(lug, bore, on=lug.face("bottom"), csk=(bore + 2 * bevel, 90))
    return s3d.at(lug, rx=90, rz=90)


def double_knuckle_leaf_mounting_holes(ob, d, thickness, width, hinge_d, bevel):
    radius = (width / 2 - (hinge_d / 2 + 2)) * math.sqrt(2)
    frames = s3d.ring(4, radius, start=45).move(y=-hinge_d / 2)
    s3d.hole(ob, d, on=frames, csk=(d + 2 * bevel, 90))
    lower = s3d.ring(4, radius, start=45, on=s3d.Frame((0, -hinge_d / 2, -thickness), normal=(0, 0, -1)))
    s3d.hole(ob, d, on=lower, csk=(d + thickness - bevel * 2, 90))
