import math
import sand3d as s3d


def four_legged_stand():
    main_support = main_support_body()
    base_bracket = hinge_bracket(main_support, "base_bracket", x=-148.22, y=-24.98, z=24.45, rx=-90)
    folding_arm = support_arm(base_bracket, "folding_arm", z=50, rz=65)
    top_hub_carriage = hub_carriage(folding_arm, "top_hub_carriage", x=-299.08, y=-139.46, rz=175)
    left_support = support_leg(top_hub_carriage, "left_support", x=-0.99, y=101.42, z=-10, rx=-180, rz=65)
    right_support = support_leg(top_hub_carriage, "right_support", x=-0.99, y=101.42, z=-40, rz=-115)
    return s3d.assembly(
        "four_legged_stand", main_support, base_bracket, folding_arm, top_hub_carriage, left_support, right_support
    )


def hinge_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    base_bracket = s3d.at(base_bracket_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", base_bracket, frame, kind="continuous")
    return base_bracket


def support_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_arm = s3d.at(folding_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", folding_arm, frame, kind="continuous")
    return folding_arm


def hub_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    top_hub_carriage = s3d.at(top_hub_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", top_hub_carriage, frame, kind="continuous")
    return top_hub_carriage


def support_leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support_leg = s3d.at(support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", support_leg, frame, kind="continuous")
    return support_leg


def main_support_body():
    pole_coupler_3 = s3d.transform(pole_coupler("pole_coupler_3"), x=-148.22, y=-19.98, z=39.03)
    support_pole_3 = s3d.transform(support_pole("support_pole_3"), x=-148.22, y=-19.98, z=189.45)
    pole_coupler_6 = s3d.transform(pole_coupler("pole_coupler_6"), x=-148.22, y=-19.98, z=339.86, rx=180, rz=180)
    return s3d.group("main_support", pole_coupler_3, support_pole_3, pole_coupler_6)


def base_bracket_body(name):
    piece = s3d.transform(hinge_plate(f"{name}_piece"), x=-1.89, y=0.88, z=25, rx=90, rz=65)
    return s3d.group(name, piece)


def folding_arm_body(name):
    piece_1 = s3d.transform(pole_coupler(f"{name}_pole_coupler_1"), x=-13.22, y=-6.17, z=-5, rx=-90, rz=115)
    piece_2 = s3d.transform(support_pole(f"{name}_support_pole"), x=-149.54, y=-69.73, z=-5, ry=90, rz=25)
    piece_3 = s3d.transform(pole_coupler(f"{name}_pole_coupler_2"), x=-285.86, y=-133.3, z=-5, rx=-90, rz=-65)
    return s3d.group(name, piece_1, piece_2, piece_3)


def top_hub_carriage_body(name):
    piece = s3d.transform(top_hub(f"{name}_piece"), x=34.37, y=50.71, z=-25, ry=-90, rz=-90)
    return s3d.group(name, piece)


def support_body(name):
    coupler = s3d.transform(pole_coupler(f"{name}_pole_coupler"), y=-14.59, z=-5, rx=90)
    pole = s3d.transform(support_pole(f"{name}_support_pole"), y=-165, z=-5, rx=90)
    return s3d.group(name, coupler, pole)


def pole_coupler(
    name, diameter=30, height=50.82, sleeve_h=30, bore_d=25, floor=5, lug_d=20, lug_t=2.5, pitch=5, pin_d=5, rim_r=1
):
    top = height / 2
    base = top - sleeve_h
    sleeve = s3d.at(s3d.extrude(name, s3d.circle(diameter), sleeve_h, both=True), z=top - sleeve_h / 2)
    s3d.hole(sleeve, bore_d, depth=sleeve_h - floor, on=s3d.Frame((0, 0, top)))
    s3d.fillet(sleeve, rim_r, edges="bottom")
    lugs = coupler_lugs(lug_d, lug_t, pitch, pin_d, base)
    return s3d.join(sleeve, lugs)


def coupler_lugs(d, t, pitch, pin_d, top):
    r = d / 2
    profile = s3d.poly([(-r, r), (r, r), (r, 0), s3d.arc(center=(0, 0), r=r, start=0, end=-180), (-r, r)])
    lug = s3d.extrude("lug", profile, t, both=True)
    s3d.hole(lug, pin_d)
    lug = s3d.at(lug, rx=90, z=top - r)
    return s3d.at(lug, on=s3d.grid(1, 3, 0, pitch), y=-t / 2)


def top_hub(name, w=80, d=90.71, h=141.42, edge_r=15, back_y=-25.36, groove_d=10, leaf_t=2.5, pin_d=3):
    apex = back_y + h / 2
    rear = back_y - 2 * edge_r
    extent = apex - rear
    profile = s3d.poly([(-extent, rear), (0, apex), (extent, rear)], fillet=edge_r)
    core = s3d.extrude(name, profile, w, both=True)
    core = s3d.fillet(core, edge_r, edges="top bottom")
    core = s3d.at(core, ry=90)
    trim = s3d.at(s3d.box("rear trim", w * 2, d * 2, h * 2), y=back_y - d, z=-h)
    core = s3d.cut(core, trim)
    seam = s3d.wire("seam", [(0, back_y, h / 2), (0, apex, 0), (0, back_y, -h / 2)], groove_d, fillet=edge_r)
    core = s3d.cut(core, seam)
    leaves = hinge_leaves(leaf_t, groove_d, pin_d, back_y, h)
    return s3d.join(core, leaves, s3d.transform(s3d.copy(leaves), mirror="x"))


def hinge_leaves(t, r, pin_d, back_y, h):
    outline = s3d.poly([s3d.arc(center=(0, 0), r=r, start=90, end=270), (r, -r), (r, r)])
    leaf = s3d.extrude("hinge leaf", outline, t, both=True)
    leaf = s3d.hole(leaf, pin_d)
    leaf = s3d.at(leaf, ry=90)
    frames = s3d.grid(3, 2, 2 * t, h - 4 * r, on=s3d.Frame((-(2 * r - t / 2), back_y - r, 0), normal=(0, -1, 0)))
    copies = s3d.at(leaf, on=frames)
    return s3d.join(copies[0], copies[1:])


def support_pole(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.0), 300.0, both=True))


def hinge_plate(
    name,
    width=40,
    length=80,
    thickness=5,
    leaf_width=20,
    leaf_t=2.5,
    pin_d=5,
    mount_d=4,
    mount_x=16,
    mount_y=20,
    pin_z=2.09,
):
    bottom = pin_z - leaf_width / 2 - thickness
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, length), thickness), z=bottom)
    s3d.hole(plate, mount_d, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))
    leaf = hinge_leaf(leaf_width, leaf_t, pin_d, pin_z)
    half = s3d.at(leaf, on=s3d.grid(1, 3, 0, 2 * leaf_t), y=length / 4 - leaf_t / 2)
    bank = s3d.join(half[0], half[1:])
    twin = s3d.transform(s3d.copy(bank), mirror="y")
    return s3d.join(plate, bank, twin)


def hinge_leaf(width, thickness, pin_d, pin_z):
    r = width / 2
    outline = s3d.poly([(-r, -r), (r, -r), (r, 0), s3d.arc(center=(0, 0), r=r, start=0, end=180), (-r, -r)])
    leaf = s3d.at(s3d.extrude("leaf", outline, thickness, both=True), rx=90, z=pin_z)
    s3d.hole(leaf, pin_d, on=s3d.Frame((0, 0, pin_z), normal=(0, 1, 0)))
    return leaf
