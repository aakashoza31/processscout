import math
import sand3d as s3d


def pulley_assembly():
    sheave_support = sheave_support_body()
    shaft_carriage = carriage(sheave_support, "shaft_carriage", x=1257.34, y=0.01, z=1078.93, ry=-90)
    return s3d.assembly("pulley_assembly", sheave_support, shaft_carriage, shaft_carriage=shaft_carriage)


def sheave_support_body():
    sheave_piece = sheave("sheave_support_sheave")
    sheave_piece = s3d.transform(sheave_piece, x=25.38, y=0.01, z=1078.93)
    return s3d.group("sheave_support", sheave_piece)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft_carriage = s3d.at(shaft_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", shaft_carriage, frame, kind="prismatic", range=(-256.5, 256.5))
    return shaft_carriage


def shaft_carriage_body(name):
    drive_shaft_piece = drive_shaft(f"{name}_drive_shaft")
    drive_shaft_piece = s3d.transform(drive_shaft_piece, z=1270, rx=90)
    bearing_plate_piece = bearing_plate(f"{name}_bearing_plate")
    bearing_plate_piece = s3d.transform(bearing_plate_piece, z=-12.7, rx=90)
    return s3d.group(name, drive_shaft_piece, bearing_plate_piece)


def drive_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(254.0), 2540.0, both=True), rx=90)


def bearing_plate(name, width=127, thickness=25.4, bore_d=63.5):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    s3d.hole(plate, bore_d)
    return s3d.at(plate, rx=90)


def sheave(name, width=1270, diameter=1778, bore_d=254, groove_r=152.4, rim_width=406.4):
    radius = diameter / 2
    shaft_r = bore_d
    hub_r = shaft_r + bore_d / 2
    shoulder = width / 2 - 2 * groove_r
    outline = s3d.poly(
        [
            (0, -width / 2),
            (shaft_r, -width / 2),
            (shaft_r, -shoulder),
            (hub_r, -shoulder),
            (hub_r, -rim_width / 2),
            (radius, -rim_width / 2),
            (radius, -groove_r),
            s3d.arc(center=(radius, 0), r=groove_r, start=270, end=90),
            (radius, rim_width / 2),
            (hub_r, rim_width / 2),
            (hub_r, shoulder),
            (shaft_r, shoulder),
            (shaft_r, width / 2),
            (0, width / 2),
        ]
    )
    wheel = s3d.revolve(name, outline)
    wheel = axial_bore(wheel, bore_d)
    return s3d.at(wheel, ry=90)


def axial_bore(wheel, diameter):
    return s3d.hole(wheel, diameter, on=wheel.face("top"))
