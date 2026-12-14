import math
import sand3d as s3d


def spotlight():
    housing_mount = housing_mount_body()
    bulb_rotor = rotor(housing_mount, "bulb_rotor", x=-11.57, y=-0.01, z=57.81, ry=35)
    return s3d.assembly("spotlight", housing_mount, bulb_rotor)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bulb_rotor = s3d.at(bulb_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bulb_rotor, frame, kind="continuous")
    return bulb_rotor


def housing_mount_body():
    mounting_plate_piece = s3d.transform(
        mounting_plate("housing_mount_mounting_plate"), x=-2.57, y=-0.01, z=46.26, rx=180, ry=-35, rz=180
    )
    spotlight_housing_piece = s3d.transform(
        spotlight_housing("housing_mount_spotlight_housing"), x=0.01, y=-0.01, z=46.47
    )
    return s3d.group("housing_mount", mounting_plate_piece, spotlight_housing_piece)


def bulb_rotor_body(name):
    bulb_rotor_piece = s3d.transform(bulb(f"{name}_piece"), x=0, y=0, z=-24.05, rx=180, ry=0, rz=90)
    return s3d.group(name, bulb_rotor_piece)


def bulb(
    name,
    d=49.5,
    height=48.1,
    rim_h=2.6,
    shoulder_z=2.95,
    neck_h=13.6,
    neck_w=17.5,
    neck_depth=11.8,
    pin_d=1.4,
    pin_length=7.5,
    pin_pitch=5.5,
):
    base_z = -height / 2
    rim = s3d.at(s3d.extrude(name, s3d.circle(d), rim_h), z=base_z)
    dome = reflector("reflector", d, base_z + rim_h, shoulder_z)
    neck = s3d.at(s3d.extrude("neck", s3d.rect(neck_w, neck_depth), neck_h, taper=2), z=shoulder_z)
    pins = s3d.at(s3d.cylinder("pin", pin_d, pin_length), on=s3d.grid(2, 1, pin_pitch), z=shoulder_z + neck_h)
    return s3d.join(rim, dome, neck, pins)


def reflector(name, d, bottom, top):
    h = top - bottom
    curve = s3d.spline(
        [
            (d * 0.465, bottom),
            (d * 0.445, bottom + h * 0.25),
            (d * 0.36, bottom + h * 0.65),
            (d * 0.215, top),
        ]
    )
    outline = s3d.poly([(0, bottom), (d * 0.465, bottom), curve, (0, top)])
    return s3d.revolve(name, outline)


def mounting_plate(name, w=140, d=60, t=15, pin_d=5.8, pin_h=11, bore_d=48, bore_depth=3, pattern_r=31.82, cx=14):
    thickness = t / 5
    spacing = pattern_r * 2 / (2**0.5)
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d), thickness, both=True), z=-t / 2 + thickness / 2)
    s3d.hole(plate, bore_d, depth=bore_depth, on=plate.face("top").move(x=cx))
    notch = s3d.at(
        s3d.extrude(name + "_notch", s3d.rect(t / 3, d / 4), thickness),
        x=-w / 2 + t / 6,
        y=d / 2 - d / 8,
        z=-t / 2,
    )
    s3d.cut(plate, notch)
    pins = s3d.at(
        s3d.cylinder(name + "_pin", pin_d, pin_h),
        on=s3d.grid(2, 2, spacing, spacing).move(x=cx),
        z=t / 2 - pin_h,
    )
    s3d.join(plate, pins)
    return plate


def spotlight_housing(
    name,
    w=134.68,
    d=60,
    h=87.25,
    t=3,
    ear_d=20,
    bridge=50,
    rear_gap=17,
    slot_w=15,
    bore_d=46.6,
    counter_d=51,
    counter_depth=2.8,
    bolt_d=6,
    bolt_depth=15,
    bolt_radius=31.82,
    tilt=35,
    base_z=-36.68,
):
    span = w - ear_d
    high = span * math.tan(math.radians(tilt))
    outline = s3d.poly([(-span / 2, base_z), (span / 2, base_z), (-span / 2, base_z + high)])
    ob = s3d.transform(s3d.extrude(name, outline, d, both=True), rx=90)
    back = -span / 2 + t
    bridge_start = back + rear_gap
    bridge_end = bridge_start + bridge
    ob = open_bay(ob, back, bridge_start, d - 2 * t, base_z + t, h * 2)
    ob = open_bay(ob, bridge_end, span / 2, d - 2 * t, base_z + t, h * 2)
    ob = open_bay(ob, bridge_start + bridge / 2, bridge_end, slot_w, base_z + t, h * 2)
    normal = (math.sin(math.radians(tilt)), 0, math.cos(math.radians(tilt)))
    face = s3d.Frame((-11.47, 0, 11.50), normal=normal)
    ob = optical_bore(ob, face, bore_d, counter_d, counter_depth)
    ob = bolt_pattern(ob, face, bolt_d, bolt_depth, bolt_radius)
    floor = s3d.at(s3d.box("floor", span, d, t), z=base_z)
    rear = s3d.at(s3d.box("rear", t, d, high - t), x=-span / 2 + t / 2, z=base_z)
    ob = s3d.join(ob, floor, rear)
    ear = s3d.cylinder("mount", ear_d, t)
    ear = s3d.hole(ear, bolt_d / 2)
    ear = s3d.at(ear, x=span / 2, z=base_z)
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(ob, ear, twin)


def open_bay(ob, start, end, width, z, height):
    tool = s3d.at(s3d.extrude("bay", s3d.rect(end - start, width), height), x=(start + end) / 2, z=z)
    return s3d.cut(ob, tool)


def optical_bore(ob, frame, d, cd, depth):
    return s3d.hole(ob, d, on=frame, cbore=(cd, depth))


def bolt_pattern(ob, frame, d, depth, r):
    return s3d.hole(ob, d, depth=depth, on=s3d.ring(4, r, start=45, on=frame))
