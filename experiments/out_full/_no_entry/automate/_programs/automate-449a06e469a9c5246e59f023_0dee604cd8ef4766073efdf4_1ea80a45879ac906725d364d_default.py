import sand3d as s3d
import math


def work_table():
    part_e = part_e_body()
    folding_support = support(part_e, "folding_support", x=-952.5, y=350, z=800, ry=90)
    screw_carriage = carriage(folding_support, "screw_carriage", x=-57.2, y=123, z=1904, rz=97.98)
    sliding_handle = handle(screw_carriage, "sliding_handle", y=442.56, z=-5, rx=90)
    return s3d.assembly("work_table", part_e, folding_support, screw_carriage, sliding_handle)


def support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_support = s3d.at(folding_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", folding_support, frame, kind="continuous")
    return folding_support


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    screw_carriage = s3d.at(screw_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", screw_carriage, frame, kind="continuous")
    return screw_carriage


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_handle = s3d.at(sliding_handle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_handle, frame, kind="prismatic", range=(0, 178.4))
    return sliding_handle


def part_e_body():
    pivot_leg_1 = s3d.transform(pivot_leg("pivot_leg_1"), x=-971.5, y=350, z=450, ry=90, rz=90)
    end_apron_rail_1 = s3d.transform(block("end_apron_rail_1", 700, 38, 89), x=971.5, y=-469, z=350, ry=90)
    tabletop_piece = s3d.transform(block("tabletop", 1955, 700, 10), y=-119, z=705)
    short_apron_rail_1 = s3d.transform(block("short_apron_rail_1", 755.5, 38, 89), x=-971.5, y=-72.25, z=655.5, rz=90)
    end_apron_rail_2 = s3d.transform(block("end_apron_rail_2", 700, 38, 89), x=-971.5, y=-469, z=350, ry=90)
    short_apron_rail_2 = s3d.transform(block("short_apron_rail_2", 755.5, 38, 89), x=971.5, y=-72.25, z=655.5, rz=90)
    slotted_brace_piece = s3d.transform(slotted_brace("slotted_brace"), y=-450, z=655.5, rx=90)
    pivot_leg_2 = s3d.transform(pivot_leg("pivot_leg_2"), x=971.5, y=350, z=450, ry=90, rz=90)
    long_apron_rail_3 = s3d.transform(block("long_apron_rail_3", 1905, 38, 89), y=350, z=555.5)
    pivot_support_rail_piece = s3d.transform(
        pivot_support_rail("pivot_support_rail"), x=971.5, y=413.5, z=650, ry=90, rz=90
    )
    return s3d.group(
        "part_e_body",
        pivot_leg_1,
        end_apron_rail_1,
        tabletop_piece,
        short_apron_rail_1,
        end_apron_rail_2,
        short_apron_rail_2,
        slotted_brace_piece,
        pivot_leg_2,
        long_apron_rail_3,
        pivot_support_rail_piece,
    )


def folding_support_body(name):
    rail_1 = s3d.transform(block(f"{name}_long_apron_rail_1", 1905, 38, 89), y=-819, z=952.5, ry=90)
    rail_2 = s3d.transform(block(f"{name}_long_apron_rail_2", 1905, 38, 89), y=119, z=952.5, ry=90)
    cross_1 = s3d.transform(cross_support_rail(f"{name}_cross_support_rail_1"), y=-350, z=19, rx=90, rz=-90)
    gusset = s3d.transform(gusset_bracket(f"{name}_gusset_bracket"), x=-52.95, y=122.95, z=1899.49, rx=90, rz=-90)
    cross_2 = s3d.transform(cross_support_rail(f"{name}_cross_support_rail_2"), y=-350, z=1886, rx=90, rz=-90)
    return s3d.group(name, rail_1, rail_2, cross_1, gusset, cross_2)


def screw_carriage_body(name):
    piece = s3d.transform(lead_screw(f"{name}_piece"), y=119.58, z=-5, rx=-90)
    return s3d.group(name, piece)


def sliding_handle_body(name):
    piece = s3d.transform(crank_handle(f"{name}_piece"), z=137.5, rx=180)
    return s3d.group(name, piece)


def pivot_leg(name, length=900, thickness=38, height=89):
    leg = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    s3d.hole(leg, 20, on=s3d.local(leg, x=-350, y=0, z=0, rx=90))
    s3d.hole(leg, 1, on=s3d.local(leg, x=0, y=0, z=0, rx=90))
    return leg


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def cross_support_rail(name, length=900, depth=38, height=89, bore_d=20, bore_x=-350):
    rail = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    s3d.hole(rail, bore_d, on=s3d.local(rail, x=bore_x, y=0, z=0, rx=90))
    return rail


def gusset_bracket(name, width=30.09, depth=11.03, height=16.9):
    t = 1
    base_depth = depth - t
    half = width / 2
    bottom = -height / 2 + t
    top = height / 2
    shoulder = (top - bottom) * 0.83
    top_half = half - shoulder
    base = s3d.at(s3d.extrude("base", s3d.rect(width, base_depth), t, both=True), y=-t / 2, z=-height / 2 + t / 2)
    outline = s3d.poly([(-half, bottom), (half, bottom), (top_half, top), (-top_half, top)])
    wall_y = depth / 2 - t / 2 - 0.01
    wall = s3d.at(s3d.extrude("wall", outline, t, both=True), rx=90, y=wall_y)
    bore_frame = s3d.Frame(origin=(-0.05, wall_y, 4.25), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(wall, 5, on=bore_frame)
    s3d.join(base, wall)
    return base


def slotted_brace(name, length=1905, width=89, height=38):
    return s3d.extrude(name, s3d.rect(length, width), height, both=True)


def crank_handle(name, w=50, d=25, h=275, bore_d=10, head_len=25):
    stem_h = h - d
    stem = s3d.at(s3d.extrude(name, s3d.rect(d, d), stem_h, both=True), z=-d / 2)
    axial = s3d.at(s3d.extrude("axial bore", s3d.circle(bore_d), 140, both=True), z=-67.5)
    point = s3d.at(s3d.cone("drill point", bore_d, bore_d / 2), z=4)
    s3d.cut(stem, axial, point)
    head = s3d.at(s3d.extrude("head", s3d.circle(w), head_len, both=True), rx=90, z=112.5)
    s3d.hole(head, bore_d, on=s3d.local(head, y=head_len / 2, rx=90))
    s3d.cut(head, s3d.at(s3d.extrude("head bore", s3d.circle(bore_d), head_len, both=True), rx=90, z=112.5))
    s3d.join(stem, head)
    return stem


def lead_screw(name, width=20.18, depth=10, height=260.84):
    eye = s3d.at(s3d.extrude("eye", s3d.circle(width), depth, both=True), z=-120.33, rx=90)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(10), 241.98, both=True), z=9.43)
    return s3d.join(eye, stem)


def pivot_support_rail(name, length=1300, width=38, height=38, bore_d=10):
    rail = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    return bore(rail, length, width, bore_d)


def bore(rail, length, width, bore_d):
    return s3d.hole(rail, bore_d, depth=width, on=s3d.local(rail, x=-length / 2 + 38, y=width / 2, rx=90))
