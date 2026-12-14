import math
import sand3d as s3d


def rotating_hopper():
    runko = runko_body()
    hopper_carriage = hopper(runko, "hopper_carriage", x=0.01, y=-0.02, z=930.04)
    return s3d.assembly("rotating_hopper", runko, hopper_carriage, hopper_carriage=hopper_carriage)


def hopper(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hopper_carriage = s3d.at(hopper_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hopper_carriage, frame, kind="continuous")
    return hopper_carriage


def runko_body():
    base_plate_piece = s3d.transform(base_plate("base_plate_piece"), x=0.01, y=-0.02, z=7.54, rx=0, ry=0, rz=0)
    shaft_bushing_piece = s3d.transform(
        shaft_bushing("shaft_bushing_piece"), x=0.01, y=-0.02, z=924.04, rx=0, ry=0, rz=0
    )
    mounting_plate_piece = s3d.transform(
        mounting_plate("mounting_plate_piece"), x=0.01, y=-0.02, z=922.54, rx=0, ry=0, rz=0
    )
    tapered_pedestal_piece = s3d.transform(
        tapered_pedestal("tapered_pedestal_piece"), x=0.01, y=-0.02, z=465.04, rx=0, ry=0, rz=0
    )
    return s3d.group("runko_body", base_plate_piece, shaft_bushing_piece, mounting_plate_piece, tapered_pedestal_piece)


def hopper_carriage_body(name):
    pivot_shaft_piece = s3d.transform(pivot_shaft(f"{name}_pivot_shaft"), x=0, y=0, z=0, rx=0, ry=0, rz=0)
    hopper_bucket_piece = s3d.transform(hopper_bucket(f"{name}_hopper_bucket"), x=0, y=0, z=125, rx=0, ry=0, rz=75)
    return s3d.group(name, pivot_shaft_piece, hopper_bucket_piece)


def base_plate(name, across=500, depth=433.01, thickness=15):
    radius = across / 2
    profile = s3d.polygon(6, radius * 2)
    plate = s3d.extrude(name, profile, thickness, both=True)
    return plate


def shaft_bushing(name):
    ob = s3d.extrude(name, s3d.circle(47.0), 12.0, both=True)
    s3d.hole(ob, 25.0)
    return s3d.at(ob)


def mounting_plate(name, w=244.8, d=212, t=15, bore_d=47):
    plate = s3d.extrude(name, s3d.polygon(6, w), t, both=True)
    s3d.hole(plate, bore_d)
    return plate


def tapered_pedestal(name, height=900, bottom_d=500, top_d=250, wall=15):
    taper = math.degrees(math.atan((bottom_d - top_d) * math.sqrt(3) / (4 * height)))
    outer = s3d.extrude(name, s3d.polygon(6, bottom_d), height, taper=taper, both=True)
    return open_core(outer, height, bottom_d, wall, taper)


def open_core(ob, height, diameter, wall, taper):
    core_d = diameter - 4 * wall / math.sqrt(3)
    tool = s3d.extrude("core", s3d.polygon(6, core_d), height, taper=taper, both=True)
    return s3d.cut(ob, tool)


def pivot_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.0), 60.0, both=True))


def hopper_bucket(name, w=260, d=260, h=240, wall=15, base_lift=10, bore_d=25, roof_drop=80):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - roof_drop),
            (0, h / 2),
            (-w / 2, h / 2 - roof_drop),
        ]
    )
    bucket = s3d.extrude(name, outline, d, both=True)
    bucket = s3d.at(bucket, rx=90)
    hollow_bucket(bucket, w, d, h, wall, base_lift)
    s3d.hole(bucket, bore_d)
    return bucket


def hollow_bucket(bucket, w, d, h, wall, base_lift):
    opening = s3d.rect(w - 2 * wall, d - 2 * wall)
    s3d.pocket(bucket, opening, depth=h, on=s3d.Frame((0, 0, -h / 2 + base_lift + wall), normal=(0, 0, -1)))
    s3d.pocket(bucket, opening, depth=base_lift, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)))
    return bucket
