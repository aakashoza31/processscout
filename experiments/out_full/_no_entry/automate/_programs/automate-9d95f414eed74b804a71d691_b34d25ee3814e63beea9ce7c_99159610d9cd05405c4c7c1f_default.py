import math
import sand3d as s3d


def crank_drive_assembly():
    part_a = part_a_body()
    small_bushing_mount = mount(part_a, "small_bushing_mount", x=-30.81, y=0.05, z=12.46, ry=90)
    large_bushing_mount = spinning_mount(part_a, "large_bushing_mount", x=22.82, y=0.05, z=12.46, ry=90)
    shaft_carriage = crankshaft(large_bushing_mount, "shaft_carriage", z=2.94, rz=145.78)
    return s3d.assembly("crank_drive_assembly", part_a, small_bushing_mount, large_bushing_mount, shaft_carriage)


def mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    small_bushing_mount = s3d.at(small_bushing_mount_body(name), on=frame)
    s3d.joint(f"{name}_spin", small_bushing_mount, frame, kind="continuous")
    return small_bushing_mount


def spinning_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    large_bushing_mount = s3d.at(large_bushing_mount_body(name), on=frame)
    s3d.joint(f"{name}_spin", large_bushing_mount, frame, kind="continuous")
    return large_bushing_mount


def crankshaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft_carriage = s3d.at(shaft_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", shaft_carriage, frame, kind="prismatic", range=(-9.4, 9.4))
    s3d.joint(f"{name}_spin", shaft_carriage, frame, kind="continuous")
    return shaft_carriage


def part_a_body():
    guide_plate_piece = s3d.transform(guide_plate("guide_plate_piece"), x=-12.9, y=0.05, z=11.61, rx=0, ry=0, rz=0)
    return s3d.group("part_a_body", guide_plate_piece)


def small_bushing_mount_body(name):
    small_bushing_mount_piece = s3d.transform(
        tube(f"{name}_piece", d=12, length=8, bore=6), x=0, y=0, z=4, rx=90, ry=0, rz=0
    )
    return s3d.group(name, small_bushing_mount_piece)


def large_bushing_mount_body(name):
    large_bushing_mount_piece = s3d.transform(
        tube(f"{name}_piece", d=14, length=20, bore=12), x=0, y=0, z=0, rx=90, ry=0, rz=0
    )
    return s3d.group(name, large_bushing_mount_piece)


def shaft_carriage_body(name):
    shaft_carriage_piece = s3d.transform(drive_shaft(f"{name}_piece"), x=0, y=0, z=-13.65, rx=0, ry=90, rz=90)
    return s3d.group(name, shaft_carriage_piece)


def guide_plate(
    name,
    w=91.44,
    d=104.14,
    t=17.14,
    rim=6.35,
    web=3.81,
    bore=12,
    bore_end=14,
    pitch=22.35,
    inner=14.54,
    zc=0.85,
    guide_d=3.39,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=10.16), t, both=True), z=zc)
    apertures(plate, w, d, t, rim, web, pitch, inner, zc)
    s3d.chamfer(plate, web / 3, edges="top")
    s3d.hole(plate, bore, on=s3d.Frame((-w / 2, 0, zc), normal=(-1, 0, 0)), depth=35.81)
    s3d.hole(plate, bore_end, on=s3d.Frame((w / 2, 0, zc), normal=(1, 0, 0)), depth=25.4)
    tool = s3d.at(s3d.cone("tapered_bore", 9.14, w - 35.81 - 25.4, d2=bore_end), ry=90, x=-w / 2 + 35.81, z=zc)
    s3d.cut(plate, tool)
    guides(plate, guide_d, pitch, d / 2 - rim, rim, t, zc)
    return plate


def apertures(plate, w, d, t, rim, web, pitch, inner, zc):
    outer = d / 2 - rim
    width = pitch - web
    for sign, angle, c in ((1, 0, 1), (-1, 30, math.sqrt(3) / 2)):
        window = s3d.at(
            s3d.extrude("window", s3d.rect(w - 2 * rim, outer - inner), t * 2, both=True),
            y=sign * (inner + outer) / 2,
            z=zc,
        )
        for count, base, direction in ((4, outer, -sign), (5, inner, sign)):
            profile = s3d.poly([(-width / 2, 0), (width / 2, 0), (0, direction * pitch * c)])
            tool = s3d.at(s3d.extrude("triangular_window", profile, t * 6, both=True), rx=-angle)
            tools = s3d.at(tool, on=s3d.grid(count, 1, pitch).move(y=sign * base, z=zc))
            for item in tools:
                s3d.intersect(item, s3d.copy(window))
            s3d.cut(plate, tools)
        s3d.delete(window)


def guides(plate, diameter, pitch, outer, rim, t, zc):
    for count, y in ((4, -pitch), (3, -outer + rim)):
        frame = s3d.Frame((0, y + t / math.sqrt(3), zc + t), normal=(0, 0.5, math.sqrt(3) / 2))
        s3d.hole(plate, diameter, on=s3d.grid(count, 1, pitch, on=frame), depth=t * 3)


def drive_shaft(
    name,
    length=93.6,
    body_d=17.88,
    rear_d=14.07,
    collar_d=13.89,
    mid_d=11.91,
    small_d=10.01,
    taper_tip_d=8.26,
    tip_d=5.99,
    rear_l=12.27,
    flange_l=5.64,
    collar_l=5.08,
    mid_l=20.32,
    small_l=15.24,
    tip_l=14.88,
    neck_l=6.83,
    flat_y=7.51,
    flange_lip=0.89,
):
    a = -length / 2
    b = a + rear_l
    c = b + flange_l
    d = c + collar_l
    e = d + mid_l
    f = e + neck_l
    g = f + small_l
    h = length / 2 - tip_l
    end = length / 2
    profile = s3d.poly(
        [
            (0, a),
            (rear_d / 2, a),
            (rear_d / 2, b),
            (body_d / 2, b),
            (body_d / 2, c),
            (collar_d / 2, c),
            (collar_d / 2, d),
            (mid_d / 2, d),
            (mid_d / 2, e),
            (small_d / 2, f),
            (small_d / 2, g),
            (taper_tip_d / 2, h),
            (tip_d / 2, h),
            (tip_d / 2, end),
            (0, end),
        ]
    )
    shaft = s3d.at(s3d.revolve(name, profile), ry=90)
    return flange_flats(shaft, b + flange_lip, c, flat_y, body_d)


def flange_flats(shaft, start, end, offset, diameter):
    tool = s3d.at(
        s3d.extrude("flat", s3d.rect(end - start, diameter), diameter, both=True),
        x=(start + end) / 2,
        y=offset + diameter / 2,
    )
    opposite = s3d.transform(s3d.copy(tool), mirror="y")
    return s3d.cut(shaft, tool, opposite)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)
