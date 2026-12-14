import math
import sand3d as s3d


def piston_cylinder():
    cylinder_mount = cylinder_mount_body()
    piston_carriage = piston_assembly(cylinder_mount, "piston_carriage", x=-0.05, y=-0.04, z=74.46)
    rod_carrier = connecting_link(piston_carriage, "rod_carrier", z=17.62, rx=-90)
    return s3d.assembly("piston_cylinder", cylinder_mount, piston_carriage, rod_carrier)


def piston_assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    piston_carriage = s3d.at(piston_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", piston_carriage, frame, kind="prismatic", range=(0, 64.9))
    return piston_carriage


def connecting_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod_carrier = s3d.at(rod_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rod_carrier, frame, kind="continuous")
    return rod_carrier


def cylinder_mount_body():
    piece = s3d.transform(cylinder("cylinder_mount_piece"), x=-0.05, y=-0.04, z=137.96)
    return s3d.group("cylinder_mount", piece)


def piston_carriage_body(name):
    pin = s3d.transform(piston_pin(f"{name}_piston_pin"), z=17.62, rx=90)
    p = s3d.transform(piston(f"{name}_piston"), z=30.32)
    return s3d.group(name, pin, p)


def rod_carrier_body(name):
    piece = s3d.transform(connecting_rod(f"{name}_piece"), y=39.69, rx=90)
    return s3d.group(name, piece)


def connecting_rod(name, length=104.78, width=31.75, thickness=25.4):
    top_z = (length - thickness) / 2
    bottom_z = (width - length) / 2
    spacing = top_z - bottom_z
    top_frame = s3d.Frame((0, 0, top_z), normal=(0, 1, 0))
    bottom_frame = s3d.Frame((0, 0, bottom_z), normal=(0, 1, 0))
    rod = s3d.extrude(name, s3d.circle(thickness), thickness, both=True, on=top_frame)
    eye = s3d.extrude("big_eye", s3d.circle(width), thickness, both=True, on=bottom_frame)
    shank = rounded_shank("shank", thickness * 0.75, thickness / 2, thickness / 4, thickness / 20, spacing)
    shank = s3d.at(shank, z=(top_z + bottom_z) / 2)
    rod = s3d.join(rod, eye, shank)
    eye_bore(rod, thickness * 0.4, top_frame)
    eye_bore(rod, thickness / 2, bottom_frame)
    return rod


def rounded_shank(name, width, depth, web, radius, length):
    x = width / 2
    y = depth / 2
    a = web / 2
    outline = s3d.poly(
        [(-x, -y), (-a, -y), (-a, -a), (a, -a), (a, -y), (x, -y), (x, y), (a, y), (a, a), (-a, a), (-a, y), (-x, y)],
        fillet=radius,
    )
    return s3d.extrude(name, outline, length, both=True)


def eye_bore(rod, diameter, frame):
    return s3d.hole(rod, diameter, on=frame)


def piston_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.16), 94.62, both=True))


def piston(name, d=101.6, h=63.5, groove_d=90.17, step=6.35, cavity_d=76.2, lower_d=88.9, boss_d=25.4, pin_d=10.16):
    r = d / 2
    root = groove_d / 2
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, -h / 2),
                (r, -h / 2),
                (r, step),
                (root, step),
                (root, 2 * step),
                (r, 2 * step),
                (r, 3 * step),
                (root, 3 * step),
                (root, 4 * step),
                (r, 4 * step),
                (r, h / 2),
                (0, h / 2),
            ]
        ),
    )
    hollow_piston(body, cavity_d, lower_d, h, step)
    pin_bosses(body, boss_d, lower_d, step)
    s3d.hole(body, pin_d, on=s3d.Frame((0, -d / 2, -2 * step), normal=(0, -1, 0)), csk=(pin_d + step * 1.2, 95))
    return body


def hollow_piston(body, cavity_d, lower_d, h, step):
    r = lower_d / 2
    upper = cavity_d / 2
    tool = s3d.revolve(
        "hollow",
        s3d.poly(
            [
                (0, -h / 2),
                (r, -h / 2),
                (r, -step / 2),
                s3d.tangent_arc((r - step / 2, 0)),
                s3d.tangent_arc((upper, step / 2)),
                (upper, 2 * step),
                s3d.tangent_arc((upper - step, 3 * step)),
                (0, 3 * step),
            ]
        ),
    )
    s3d.cut(body, tool)


def pin_bosses(body, boss_d, lower_d, step):
    length = lower_d / 2 - boss_d / 2
    cap = s3d.extrude("boss", s3d.circle(boss_d), length)
    cap = s3d.at(cap, rx=90, y=lower_d / 2, z=-2 * step)
    web = s3d.extrude("boss web", s3d.rect(boss_d, length), 4 * step)
    web = s3d.at(web, y=(lower_d / 2 + boss_d / 2) / 2, z=-2 * step)
    half = s3d.join(cap, web)
    other = s3d.transform(s3d.copy(half), mirror="y")
    bridge = s3d.at(s3d.extrude("crown rib", s3d.rect(boss_d, lower_d), 2 * step), z=step)
    s3d.join(body, half, other, bridge)


def cylinder(name):
    ob = s3d.extrude(name, s3d.circle(114.3), 127.0, both=True)
    s3d.hole(ob, 101.6)
    return s3d.at(ob)
