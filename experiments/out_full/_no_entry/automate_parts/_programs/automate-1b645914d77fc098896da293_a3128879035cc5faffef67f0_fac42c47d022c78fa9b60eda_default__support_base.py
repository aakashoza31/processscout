import math

import sand3d as s3d


def support_base_alone():
    b0 = support_base_body()
    return s3d.assembly("support_base_alone", b0)


def support_base_body():
    return s3d.group(
        "support_base_body",
        s3d.transform(support_base("support_base"), x=0, y=0, z=38.15, rx=0, ry=0, rz=0),
    )


def support_base(
    name,
    w=1703.48,
    d=794.47,
    h=76.29,
    rod_d=50.8,
    cross_length=984.75,
    rear_y=280.44,
    tip_y=142.67,
    end_x=817.57,
    end_y=-363.03,
):
    zc = -h / 2 + rod_d / 2
    half = cross_length / 2
    web = s3d.at(
        s3d.extrude(
            name,
            s3d.poly([(-half, rear_y), (half, rear_y), (rod_d, tip_y), (-rod_d, tip_y)]),
            rod_d,
            both=True,
        ),
        z=zc,
    )
    cross = brace_rod("cross", (-half, rear_y), (half, rear_y), rod_d, zc)
    side = brace_rod("leg", (-end_x, end_y), (-half, rear_y), rod_d, zc)
    side2 = s3d.transform(s3d.copy(side), mirror="x")
    diag = brace_rod("rim", (-half, rear_y), (-rod_d, tip_y), rod_d, zc)
    diag2 = s3d.transform(s3d.copy(diag), mirror="x")
    s3d.join(web, cross, side, side2, diag, diag2)
    cap = s3d.at(s3d.sphere("corner", rod_d), x=-half, y=rear_y, z=zc - rod_d / 2)
    cap2 = s3d.transform(s3d.copy(cap), mirror="x")
    s3d.join(web, cap, cap2)
    add_mount(web, rod_d, h, tip_y, rear_y)
    return web


def brace_rod(name, a, b, d, z):
    length = math.hypot(b[0] - a[0], b[1] - a[1])
    angle = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    return s3d.at(
        s3d.extrude(name, s3d.circle(d), length, both=True),
        x=(a[0] + b[0]) / 2,
        y=(a[1] + b[1]) / 2,
        z=z,
        ry=90,
        rz=angle,
    )


def add_mount(ob, d, h, front, back):
    y = (front + back) / 2
    boss = s3d.at(s3d.cylinder("mount", d * 2, h - d), y=y, z=-h / 2 + d)
    s3d.join(ob, boss)
    return ob
