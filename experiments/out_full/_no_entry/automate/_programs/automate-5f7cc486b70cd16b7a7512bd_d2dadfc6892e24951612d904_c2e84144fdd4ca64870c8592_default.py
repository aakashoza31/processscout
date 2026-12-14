import math
import sand3d as s3d


def flanged_bushing():
    fixed_support = fixed_support_body()
    flange_carrier = flange(fixed_support, "flange_carrier", x=-0.26, y=25.41, z=31.7, rx=90)
    return s3d.assembly("flanged_bushing", fixed_support, flange_carrier)


def flange(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    flange_carrier = s3d.at(flange_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", flange_carrier, frame, kind="continuous")
    return flange_carrier


def fixed_support_body():
    bushing_sleeve_piece = s3d.transform(
        bushing_sleeve("fixed_support_piece"), x=-0.26, y=0.01, z=31.7, rx=0, ry=0, rz=0
    )
    return s3d.group("fixed_support", bushing_sleeve_piece)


def flange_carrier_body(name):
    flange_carrier_piece = s3d.transform(mounting_flange(f"{name}_piece"), x=0.29, y=0, z=3.18, rx=90, ry=0, rz=0)
    return s3d.group(name, flange_carrier_piece)


def bushing_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(57.15), 50.8, both=True)
    s3d.hole(ob, 50.8)
    return s3d.at(ob, rx=90)


def mounting_flange(
    name,
    t=6.35,
    h=63.5,
    center_d=57.15,
    mount_d=6.76,
    pitch=76.4,
    right_d=19.05,
    left_d=19.46,
    center_x=0.2,
    mount_mid=0.1,
    crown_arc=80,
    ear_arc=120,
):
    outline = flange_outline(h / 2, center_x, pitch, mount_mid, left_d / 2, right_d / 2, crown_arc, ear_arc)
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, center_d, on=(center_x, 0))
    s3d.hole(plate, mount_d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((mount_mid, 0, 0))))
    return s3d.at(plate, rx=90)


def flange_outline(radius, cx, pitch, mid, left_r, right_r, crown_arc, ear_arc):
    a = (180 - crown_arc) / 2
    b = ear_arc / 2
    return s3d.poly(
        [
            s3d.arc(center=(mid + pitch / 2, 0), r=right_r, start=-b, end=b),
            s3d.arc(center=(cx, 0), r=radius, start=a, end=180 - a),
            s3d.arc(center=(mid - pitch / 2, 0), r=left_r, start=180 - b, end=180 + b),
            s3d.arc(center=(cx, 0), r=radius, start=180 + a, end=360 - a),
        ]
    )
