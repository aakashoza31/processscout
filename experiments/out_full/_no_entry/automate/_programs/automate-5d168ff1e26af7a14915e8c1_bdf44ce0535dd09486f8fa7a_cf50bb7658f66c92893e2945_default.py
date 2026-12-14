import math
import sand3d as s3d


def paper_cutter():
    klammer_oben = klammer_oben_body()
    pivot_shaft = hinge_pin(klammer_oben, "pivot_shaft", x=27.17, y=-20, z=47.21, rx=90)
    lower_clamp_carrier = lower_jaw(klammer_oben, "lower_clamp_carrier", x=27.17, y=-20, z=47.21, rx=90)
    clamp_adjuster = adjustment_screw(klammer_oben, "clamp_adjuster", x=-38.47, z=41.01, ry=5.93)
    return s3d.assembly("paper_cutter", klammer_oben, pivot_shaft, lower_clamp_carrier, clamp_adjuster)


def hinge_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_shaft = s3d.at(pivot_shaft_body(f"{name}_pivot_shaft"), on=frame)
    s3d.joint(f"{name}_spin", pivot_shaft, frame, kind="continuous")
    return pivot_shaft


def lower_jaw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_clamp_carrier = s3d.at(lower_clamp_carrier_body(f"{name}_lower_clamp"), on=frame)
    s3d.joint(f"{name}_spin", lower_clamp_carrier, frame, kind="continuous")
    return lower_clamp_carrier


def adjustment_screw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    clamp_adjuster = s3d.at(clamp_adjuster_body(f"{name}_screw"), on=frame)
    s3d.joint(f"{name}_slide", clamp_adjuster, frame, kind="prismatic", range=(0, 37.4))
    s3d.joint(f"{name}_spin", clamp_adjuster, frame, kind="continuous")
    return clamp_adjuster


def klammer_oben_body():
    upper = s3d.transform(upper_clamp("klammer_oben_upper_clamp"), x=-1.1, y=0, z=67.8)
    blade = s3d.transform(cutting_blade("klammer_oben_cutting_blade"), x=45.94, y=-0.46, z=47.22)
    return s3d.group("klammer_oben_body", upper, blade)


def pivot_shaft_body(name):
    piece = s3d.transform(pivot_pin(f"{name}_piece"), x=0, y=0, z=-20, rx=90)
    return s3d.group(name, piece)


def lower_clamp_carrier_body(name):
    piece = s3d.transform(lower_clamp(f"{name}_piece"), x=-28.4, y=-20.59, z=-20, rx=-90)
    return s3d.group(name, piece)


def clamp_adjuster_body(name):
    piece = s3d.transform(clamp_screw(f"{name}_piece"), x=0, y=0, z=10.61, rx=180, rz=-90.11)
    return s3d.group(name, piece)


def upper_clamp(
    name,
    length=107.78,
    width=40.03,
    height=53.22,
    thickness=7.25,
    slope=6.36,
    hinge_x=28.27,
    hinge_z=-20.59,
    hinge_d=12.01,
    pin_d=6,
    hinge_pitch=11.66,
    groove_d=4,
    groove_pitch=8,
    screw_d=10.48,
    land_d=14,
):
    left = -length / 2
    top = height / 2
    radius = 170.9 / 2
    cx, cz = 13.37, -96.64
    a = math.degrees(math.acos((length / 2 - cx) / radius))
    side = s3d.poly(
        [
            (left, -10.75),
            (-49.7, top),
            (-45.7, top - 0.7),
            (-48.9, -4.3),
            (cx + radius * math.cos(math.radians(81.5)), cz + radius * math.sin(math.radians(81.5))),
            s3d.arc(center=(cx, cz), r=radius, start=81.5, end=a),
            (length / 2, hinge_z),
            (hinge_x, hinge_z),
            (left, -10.75),
        ]
    )
    part = s3d.at(s3d.extrude(name, side, width, both=True), rx=90)
    normal = (math.sin(math.radians(slope)), 0, math.cos(math.radians(slope)))
    screw_frame = s3d.Frame(origin=(-35.58, 0, 0), normal=normal)
    land = s3d.extrude("screw_land", s3d.circle(land_d), -height, on=screw_frame)
    land = s3d.intersect(land, s3d.copy(part))
    part = add_grooves(part, groove_d, groove_pitch, slope)
    part = s3d.join(part, land)
    part = add_hinge(part, hinge_x, hinge_z, hinge_d, pin_d, width, hinge_pitch)
    part = s3d.hole(part, screw_d, on=screw_frame)
    slot_frame = s3d.Frame(
        origin=(-52, 0, top - 6),
        normal=(-math.cos(math.radians(slope)), 0, math.sin(math.radians(slope))),
        up=(0, 0, 1),
    )
    part = s3d.pocket(part, s3d.slot(width - 6, 3), on=slot_frame, depth=thickness * 2)
    return part


def add_grooves(part, diameter, pitch, slope):
    frame = s3d.Frame(
        origin=(-15, 0, -8), normal=(math.sin(math.radians(slope)), 0, math.cos(math.radians(slope))), up=(0, 1, 0)
    )
    return s3d.pocket(
        part, s3d.rect(68, diameter, r=diameter / 2), depth=diameter, on=s3d.grid(1, 4, 0, pitch, on=frame)
    )


def add_hinge(part, x, z, diameter, bore, width, pitch):
    knuckle = s3d.extrude("knuckle", s3d.circle(diameter), width - 3 * pitch, both=True)
    knuckles = s3d.at(knuckle, on=s3d.grid(1, 4, 0, pitch), rx=90, x=x, z=z)
    part = s3d.join(part, knuckles)
    return s3d.hole(part, bore, on=s3d.Frame(origin=(x, 0, z), normal=(0, 1, 0)))


def cutting_blade(name, w=18.3, h=35.85, t=0.38):
    outline = s3d.poly(
        [
            (-w / 2, h / 2),
            (-8.72, 18.0 - 0.075),
            (-8.05, 16.65),
            (-7.45, 16.9),
            s3d.arc(center=(7.33, 68.7), r=107.75 / 2, start=254.07, end=271.94),
            (w / 2, -16.45),
            (8.58, -16.65),
            (w / 2, -h / 2),
            (7.45, -14.8),
            (-6.5, 11.95),
            (-7.25, 13.2),
            (-w / 2, h / 2),
        ]
    )
    blade = s3d.extrude(name, outline, t, both=True)
    return blade_opening(blade, t)


def blade_opening(blade, t):
    profile = s3d.poly(
        [
            s3d.arc(center=(-2.32, 10.96), r=2.11 / 2, start=86, end=216),
            (-1.52, 7.2),
            (-1.82, 6.2),
            (-0.48, 3.65),
            (-0.28, 2.35),
            (5 - 1.96 / 2 * 0.88, -5.76 - 1.96 / 2 * 0.475),
            s3d.arc(center=(5, -5.76), r=1.96 / 2, start=208.36, end=360),
            (5.98, 10.48),
            s3d.arc(center=(4.925, 10.48), r=2.11 / 2, start=0, end=86),
            (-2.32 + 0.074, 12.012),
        ]
    )
    return s3d.pocket(blade, profile, on=blade.face("top"), depth=t * 2)


def clamp_screw(name, base_d=22, lobe_d=3.46, shaft_d=10, shaft_l=21, tip_d=8):
    foot_z = -(shaft_l / 2 + 2)
    foot = s3d.at(s3d.extrude("foot", s3d.circle(base_d), 4, both=True), z=foot_z)
    lobes = s3d.at(s3d.cylinder("lobe", lobe_d, 4), z=foot_z - 2)
    lobes = s3d.at(lobes, on=s3d.ring(8, base_d / 2))
    shaft = s3d.at(s3d.thread("threaded_shaft", shaft_d, shaft_l, 2.2), z=-shaft_l / 2)
    core = s3d.at(s3d.cylinder("core", shaft_d - 2, shaft_l), z=-shaft_l / 2)
    tip = s3d.at(s3d.sphere("tip", tip_d), z=shaft_l / 2 - tip_d / 2)
    s3d.join(foot, lobes, shaft, core, tip)
    return foot


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(7.8), 40.0, both=True), rx=90)


def lower_clamp(
    name,
    w=107.76,
    d=40,
    h=53.19,
    hinge_x=28.27,
    hinge_z=20.59,
    hinge_d=12.01,
    bore_d=6,
    pitch=11.85,
    radius=85.45,
    curve_x=13.37,
    curve_z=96.64,
    wall=4,
    groove_length=68.2,
    groove_pitch=8,
    lug_length=5.83,
    clearance_d=13,
    clearance_pitch=11.52,
):
    left = -w / 2
    right = w / 2
    end_x = curve_x + math.sqrt(radius**2 - (curve_z - hinge_z) ** 2)
    end_angle = 360 - math.degrees(math.acos((end_x - curve_x) / radius))
    outline = s3d.poly(
        [
            (left, 10.74),
            (hinge_x, 19.79),
            (right, hinge_z),
            (end_x, hinge_z),
            s3d.arc(center=(curve_x, curve_z), r=radius, start=end_angle, end=270),
            (left + wall, 4.1),
            (left + 7, -h / 2 + 1),
            (left + 3, -h / 2),
        ]
    )
    part = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    part = add_knuckles(part, hinge_x, hinge_z, hinge_d, bore_d, pitch, lug_length, d, clearance_d, clearance_pitch)
    part = underside_reliefs(part, left, groove_length, groove_pitch, wall)
    slot_frame = s3d.Frame((left - wall, 0, -h / 2 + wall * 2), normal=(-1, 0, 0))
    return s3d.pocket(part, s3d.slot(d - wall * 2, wall), depth=wall * 4, on=slot_frame)


def add_knuckles(part, x, z, diameter, bore, pitch, length, depth, clearance_d, clearance_pitch):
    knuckle = s3d.extrude("knuckle", s3d.circle(diameter), length, both=True)
    knuckles = s3d.at(knuckle, on=s3d.grid(1, 3, 0, pitch), rx=90, x=x, z=z)
    part = s3d.join(part, knuckles)
    gap = clearance_pitch - length
    frames = s3d.grid(1, 4, 0, clearance_pitch).move(x=x, z=z, y=-gap / 2).turn(rx=90)
    part = s3d.hole(part, clearance_d, depth=gap, on=frames)
    return s3d.hole(part, bore, on=s3d.Frame((x, -depth / 2, z), normal=(0, -1, 0)))


def underside_reliefs(part, left, length, pitch, width):
    slope = math.degrees(math.atan(0.11 / 0.99))
    cutter = s3d.extrude("relief", s3d.rect(width * 2, width, r=width / 4), length, both=True)
    cutters = s3d.at(cutter, on=s3d.grid(1, 4, 0, pitch), ry=90 - slope, x=left + length / 2, z=7.5)
    return s3d.cut(part, cutters)
