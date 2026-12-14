import math
import sand3d as s3d


def pivoting_wall_mount():
    mount = mount_body()
    pivoting_support = pivot_mount(mount, "pivoting_support", x=-1.56, y=-0.04, z=11.53, ry=90)
    return s3d.assembly("pivoting_wall_mount", mount, pivoting_support, pivoting_support=pivoting_support)


def pivot_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_support = s3d.at(pivoting_support_body(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_spin", pivoting_support, frame, kind="continuous")
    return pivoting_support


def mount_body():
    mounting_plate_piece = s3d.transform(mounting_plate("mounting_plate_piece"), x=0.04, y=1.36, z=31.78)
    support_bracket_piece = s3d.transform(support_bracket("support_bracket_piece"), x=0.04, y=-0.54, z=19.53)
    return s3d.group("mount_body", mounting_plate_piece, support_bracket_piece)


def pivoting_support_body(name):
    piece = s3d.transform(pivot_base(f"{name}_piece"), x=3.25, y=0, z=1.9, ry=90, rz=180)
    return s3d.group(name, piece)


def mounting_plate(
    name,
    w=60,
    d=12.4,
    h=16.5,
    wall=2,
    end_wall=2.2,
    lip=2.5,
    stem=3,
    flange=8,
    floor=1.5,
    catch_pitch=18,
    catch_height=5,
    catch_width=3,
    catch_tip=4.5,
):
    front = d / 2 - 6
    back = -d / 2
    web = s3d.at(s3d.extrude(name, s3d.rect(w, wall), h, both=True), y=front - wall / 2)
    base = s3d.at(s3d.box("floor", w, front - back - wall, floor), y=(back + front - wall) / 2, z=-h / 2)
    end = s3d.extrude(
        "end rail",
        s3d.poly(
            [
                (-w / 2, back),
                (-w / 2 + end_wall + lip, back),
                (-w / 2 + end_wall + lip, back + wall),
                (-w / 2 + end_wall, back + wall),
                (-w / 2 + end_wall, front - wall),
                (-w / 2, front - wall),
            ]
        ),
        h,
        both=True,
    )
    other = s3d.transform(s3d.copy(end), mirror="x")
    middle = s3d.extrude(
        "middle rail",
        s3d.poly(
            [
                (-flange / 2, back),
                (flange / 2, back),
                (flange / 2, back + wall),
                (stem / 2, back + wall),
                (stem / 2, front - wall),
                (-stem / 2, front - wall),
                (-stem / 2, back + wall),
                (-flange / 2, back + wall),
            ]
        ),
        h,
        both=True,
    )
    s3d.join(web, base, end, other, middle)
    return add_catches(web, h, front, d / 2, catch_pitch, catch_height, catch_width, catch_tip, wall)


def add_catches(ob, height, front, reach, pitch, depth, width, tip, radius):
    centre = -pitch / 2
    outline = s3d.poly(
        [
            (centre - radius, front),
            (centre - radius + width, front),
            (centre - radius + width, reach - width),
            (-tip, reach - width),
            (-tip, reach),
            (centre, reach),
            s3d.arc(center=(centre, reach - radius), r=radius, start=90, end=180),
        ]
    )
    catch = s3d.at(s3d.extrude("catch", outline, depth), z=-height / 2)
    twin = s3d.transform(s3d.copy(catch), mirror="x")
    return s3d.join(ob, catch, twin)


def pivot_base(name, diameter=24, height=16.5, plate=2.5, lug=2.6, gap=3.8, hole_d=3.3):
    bottom = -height / 2
    base_z = bottom + plate / 2
    ear_bottom = bottom + plate
    pivot_z = 3.25
    ear_radius = 5
    ear_height = pivot_z - ear_bottom
    base = s3d.at(s3d.extrude(name, s3d.circle(diameter), plate, both=True), z=base_z)
    s3d.hole(base, hole_d, depth=plate, on=[(0, 9), (-7.79, -4.5), (7.79, -4.5)])
    ears = []
    for x in (-4.5, 1.9):
        middle = x + lug / 2
        stem = s3d.at(
            s3d.extrude(name + "_stem", s3d.rect(lug, 2 * ear_radius), ear_height + 0.02, both=True),
            x=middle,
            z=(ear_bottom + pivot_z) / 2,
        )
        crown = s3d.at(
            s3d.extrude(name + "_crown", s3d.circle(2 * ear_radius), lug, both=True), x=middle, z=pivot_z, ry=90
        )
        ears.append(s3d.join(stem, crown))
    part = s3d.join(base, ears)
    s3d.hole(
        part,
        hole_d,
        on=[s3d.Frame((-3.2, 0, pivot_z), normal=(1, 0, 0)), s3d.Frame((3.2, 0, pivot_z), normal=(1, 0, 0))],
    )
    return part


def support_bracket(
    name, w=22, d=9, h=24, wall_w=15.2, wall_t=2.4, lug_t=3, lug_d=8, bore_d=3.3, corner_r=0.5, slope=0.2
):
    plate_t = h / 12
    plate_z = h / 12
    wall_h = h / 3
    plate = s3d.at(s3d.box(name, w, d, plate_t), z=plate_z)
    wall = s3d.at(
        s3d.extrude("wall", s3d.rect(wall_w, wall_t, r=corner_r), wall_h), y=(d - wall_t) / 2, z=plate_z + plate_t
    )
    lug = mounting_lug(lug_t, lug_d, bore_d, d / 2, -h / 3, plate_z, slope)
    return s3d.join(plate, wall, lug)


def mounting_lug(thickness, diameter, bore, back, center_z, top, slope):
    radius = diameter / 2
    center_y = back - radius
    tangent_y = center_y - radius / math.sqrt(1 + slope * slope)
    tangent_z = center_z + radius * slope / math.sqrt(1 + slope * slope)
    top_y = tangent_y + slope * (top - tangent_z)
    outline = s3d.poly(
        [
            (top_y, top),
            (back, top),
            (back, center_z),
            s3d.arc(center=(center_y, center_z), r=radius, start=0, end=-180 - math.degrees(math.atan(slope))),
        ]
    )
    lug = s3d.extrude("lug", outline, thickness, both=True)
    lug = s3d.at(lug, rx=90, rz=90)
    return s3d.hole(lug, bore, on=s3d.Frame((thickness / 2, center_y, center_z), normal=(1, 0, 0)))
