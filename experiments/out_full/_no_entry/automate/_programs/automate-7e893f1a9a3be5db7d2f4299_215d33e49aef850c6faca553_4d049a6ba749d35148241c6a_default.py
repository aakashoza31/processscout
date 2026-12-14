import math
import sand3d as s3d


def crank_mechanism():
    fixed_support = fixed_support_body()
    rotating_crank = crank(fixed_support, "rotating_crank", x=-6.78, y=6.26, z=78, rx=-180, rz=-180)
    return s3d.assembly("crank_mechanism", fixed_support, rotating_crank)


def crank(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_arm = s3d.at(rotating_crank_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crank_arm, frame, kind="continuous")
    return crank_arm


def fixed_support_body():
    mounting_base_piece = s3d.transform(mounting_base("mounting_base_piece"), x=-0.03, y=-0.01, z=45, rz=-30)
    return s3d.group("fixed_support", mounting_base_piece)


def rotating_crank_body(name):
    name_piece = s3d.transform(crank_arm(f"{name}_piece"), x=0, y=4, z=19)
    return s3d.group(name, name_piece)


def mounting_base(
    name,
    w=105,
    d=80,
    h=90,
    tier=20,
    upper_w=55,
    draft=10,
    bore_d=10,
    pitch_x=76,
    pitch_y=51,
    shaft_d=15,
    shaft_x=-8.97,
    shaft_y=2.05,
):
    inset = tier * math.tan(math.radians(draft))
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), tier, taper=draft), z=-h / 2)
    raised = s3d.at(s3d.extrude("raised", s3d.rect(upper_w, d - 2 * inset), tier, taper=draft), z=-h / 2 + tier)
    base = s3d.join(base, raised)
    base = mounting_bores(base, bore_d, pitch_x, pitch_y, h, tier)
    pin = s3d.at(s3d.cylinder("shaft", shaft_d, h - 2 * tier), x=shaft_x, y=shaft_y, z=-h / 2 + 2 * tier)
    return s3d.join(base, pin)


def mounting_bores(part, diameter, px, py, height, tier):
    frames = s3d.grid(2, 2, px, py, on=s3d.Frame((0, 0, -height / 2 + tier)))
    return s3d.hole(part, diameter, depth=tier, on=frames)


def crank_arm(name, w=40, length=72, thick=38, bore_d=15):
    arm = s3d.extrude(
        name,
        s3d.poly(
            [
                (-w / 4, -length / 2),
                (w / 4, -length / 2),
                (w / 2, -length / 4),
                (w / 2, -length / 10),
                (w / 4, length / 6),
                (w * 0.42, length / 6),
                (w * 0.08, length / 2),
                (0, length * 0.90 / 2),
                (-w * 0.08, length / 2),
                (-w * 0.42, length / 6),
                (-w / 4, length / 6),
                (-w / 2, -length / 10),
                (-w / 2, -length / 4),
            ]
        ),
        thick,
        both=True,
    )
    make_bore(arm, bore_d)
    return arm


def make_bore(ob, d):
    s3d.hole(ob, d, on=s3d.local(ob, y=-4))
