import math
import sand3d as s3d


def model_rocket():
    ps_ii_2_body_tube = ps_ii_2_body_tube_body()
    sliding_tube = telescoping_tube(ps_ii_2_body_tube, "sliding_tube", z=342.9, rx=180)
    coupler_mount = coupler(sliding_tube, "coupler_mount")
    return s3d.assembly("model_rocket", ps_ii_2_body_tube, sliding_tube, coupler_mount)


def telescoping_tube(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_tube = s3d.at(sliding_tube_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_tube, frame, kind="prismatic", range=(-445.1, 0))
    s3d.joint(f"{name}_spin", sliding_tube, frame, kind="continuous")
    return sliding_tube


def coupler(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    coupler_mount = s3d.at(coupler_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", coupler_mount, frame, kind="prismatic", range=(0, 292.1))
    s3d.joint(f"{name}_spin", coupler_mount, frame, kind="continuous")
    return coupler_mount


def ps_ii_2_body_tube_body():
    nose = s3d.transform(nose_cone("nose_cone"), z=724.31)
    tube_piece = s3d.transform(tube("body_tube_2", d=50.8, length=342.9, bore=49.78), z=514.35)
    return s3d.group("ps_ii_2_body_tube_body", nose, tube_piece)


def sliding_tube_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=50.8, length=342.9, bore=49.78), z=171.45)
    return s3d.group(name, piece)


def coupler_mount_body(name):
    piece = tube(f"{name}_piece", d=51.82, length=101.6, bore=50.8)
    return s3d.group(name, piece)


def nose_cone(name, length=127.32, base_d=52.32, skirt_h=25.4, skirt_d=47.24, wall=0.79, cap_wall=0.25):
    radius = base_d / 2
    shoulder = -length / 2 + skirt_h
    height = length - skirt_h
    rho = (height * height + radius * radius) / (2 * radius)
    angle = math.degrees(math.atan2(height, rho - radius))
    outer = s3d.arc(center=(radius - rho, shoulder), r=rho, start=0, end=angle)
    inner_r = radius - cap_wall
    inner_h = height - cap_wall
    inner_rho = (inner_h * inner_h + inner_r * inner_r) / (2 * inner_r)
    inner_angle = math.degrees(math.atan2(inner_h, inner_rho - inner_r))
    inner = s3d.arc(center=(inner_r - inner_rho, shoulder), r=inner_rho, start=inner_angle, end=0)
    outline = s3d.poly([(radius, shoulder), outer, (0, length / 2 - cap_wall), inner, (inner_r, shoulder)])
    nose = s3d.revolve(name, outline)
    skirt = mounting_skirt(skirt_d, base_d, skirt_h, wall, shoulder)
    diaphragm = s3d.at(s3d.cylinder("diaphragm", base_d, cap_wall), z=shoulder - cap_wall)
    return s3d.join(nose, skirt, diaphragm)


def mounting_skirt(bottom_d, top_d, height, wall, top_z):
    outline = [
        (bottom_d / 2, top_z - height),
        (top_d / 2, top_z),
        (top_d / 2 - wall, top_z),
        (bottom_d / 2 - wall, top_z - height),
    ]
    return s3d.revolve("mounting skirt", outline)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)
