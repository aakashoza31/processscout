import sand3d as s3d


def shovel():
    handle = handle_body()
    blade = spinning_blade(handle, "blade", x=-70.57, y=-0.01, z=56.61, ry=-90)
    grip = sliding_grip(blade, "grip", z=78.94, rz=-160.83)
    return s3d.assembly("shovel", handle, blade, grip)


def spinning_blade(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    blade = s3d.at(blade_body(name), on=frame)
    s3d.joint(f"{name}_spin", blade, frame, kind="continuous")
    return blade


def sliding_grip(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    grip = s3d.at(grip_body(name), on=frame)
    s3d.joint(f"{name}_slide", grip, frame, kind="prismatic", range=(-220.1, 0))
    return grip


def handle_body():
    piece = s3d.transform(handle_tube("handle_piece"), x=-24.56, y=-0.01, z=56.61)
    return s3d.group("handle", piece)


def blade_body(name):
    piece = s3d.transform(shovel_head(f"{name}_piece"), z=-110.69, ry=90, rz=-70.83)
    return s3d.group(name, piece)


def grip_body(name):
    piece = s3d.transform(cross_handle(f"{name}_piece"), z=-39.47, ry=90, rz=90)
    return s3d.group(name, piece)


def shovel_head(name, width=221.38, depth=107.94, thickness=30, shaft_d=10, shaft_length=124.13):
    blade_width = width - shaft_length
    blade = s3d.extrude(name, s3d.rect(blade_width, depth), thickness, both=True)
    blade = s3d.at(blade, x=shaft_length / 2)
    shaft = s3d.extrude(name + "_shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, x=-48.62, ry=90)
    return s3d.join(blade, shaft)


def handle_tube(name):
    ob = s3d.extrude(name, s3d.circle(15.0), 92.03, both=True)
    s3d.hole(ob, 13.0)
    return s3d.at(ob, ry=90)


def cross_handle(name, width=81.4, span=116.37, outer_d=10, bore_d=8):
    branch_length = width - outer_d / 2
    branch = s3d.at(s3d.tube("branch", outer_d, bore_d, branch_length), x=-width / 2 + outer_d / 2, ry=90)
    crossbar = s3d.at(s3d.tube("crossbar", outer_d, bore_d, span), x=-width / 2 + outer_d / 2, y=span / 2, rx=90)
    return s3d.join(branch, crossbar)
