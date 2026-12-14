import sand3d as s3d


def three_tube_holder():
    hub_mount = hub_mount_body()
    center_tube = support_tube(hub_mount, "center_tube", x=110.71, y=-8.85, z=127.63, rx=180)
    left_tube = support_tube(
        hub_mount, "left_tube", x=43.28, y=154.94, z=47.83, rx=-128.9, ry=-5.56, rz=11.59, range=(-50, 50)
    )
    right_tube = support_tube(
        hub_mount, "right_tube", x=116.13, y=47.91, z=173.26, rx=-145.28, ry=-40.51, rz=-17.1, range=(0, 32)
    )
    return s3d.assembly("three_tube_holder", hub_mount, center_tube, left_tube, right_tube)


def support_tube(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(0, 36)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    tube = s3d.at(tube_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", tube, frame, kind="prismatic", range=range)
    return tube


def hub_mount_body():
    tube_hub_piece = tube_hub("tube_hub_piece")
    tube_hub_piece = s3d.transform(tube_hub_piece, x=95.52, y=28.66, z=143.03, rx=26.57, ry=-14.48, rz=0)
    return s3d.group("hub_mount", tube_hub_piece)


def tube_body(name):
    piece = hollow_tube(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-200, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def tube_hub(
    name,
    diameter=170,
    height=50,
    bore_d=39,
    pattern_r=42.66,
    rim_r=15,
    tilt=30,
    phase=40,
    center_x=2.66,
    center_y=0.02,
    center_z=0.14,
    body_z=-0.11,
):
    body = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    body = s3d.at(body, z=body_z)
    s3d.fillet(body, rim_r, edges="top bottom")
    return angled_bores(body, bore_d, pattern_r, tilt, phase, center_x, center_y, center_z)


def angled_bores(body, diameter, radius, tilt, phase, x, y, z):
    frames = s3d.ring(3, radius, start=phase, on=s3d.Frame((x, y, z)))
    frames = [frame.turn(ry=tilt, rz=180 - phase) for frame in frames]
    return s3d.hole(body, diameter, on=frames)


def hollow_tube(name):
    ob = s3d.extrude(name, s3d.circle(38.0), 500.0, both=True)
    s3d.hole(ob, 30.0)
    return s3d.at(ob)
