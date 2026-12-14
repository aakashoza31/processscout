import sand3d as s3d


def mounting_bar():
    fixed_mount = fixed_mount_body()
    sliding_rail = rail(fixed_mount, "sliding_rail", x=-345.03, y=0.01, z=7, rx=90)
    left_mount = mount(sliding_rail, "left_mount", x=690, rz=-180)
    center_mount = mount(sliding_rail, "center_mount", y=-5)
    right_mount = mount(sliding_rail, "right_mount", x=690, y=-5, rx=180, rz=180)
    return s3d.assembly("mounting_bar", fixed_mount, sliding_rail, left_mount, center_mount, right_mount)


def rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail_body = s3d.at(sliding_rail_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", rail_body, frame, kind="prismatic", range=(-10, 10))
    return rail_body


def mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    mount_body_part = s3d.at(mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", mount_body_part, frame, kind="prismatic", range=(-10, 10))
    return mount_body_part


def fixed_mount_body():
    plate = s3d.transform(mounting_plate("mounting_plate_1"), x=-295.03, y=0.01, z=8, rz=180)
    return s3d.group("fixed_mount", plate)


def sliding_rail_body(name):
    piece = s3d.transform(support_rail(f"{name}_piece"), x=345, y=-2.5, z=0, rx=90)
    return s3d.group(name, piece)


def mount_body(name):
    piece = s3d.transform(mounting_plate(f"{name}_piece"), x=50, y=-1, z=0, rx=-90, rz=180)
    return s3d.group(name, piece)


def mounting_plate(name, width=100, depth=100, thickness=2, bore_d=14):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d, on=[(-35, 35), (35, 35), (0, 0), (35, -35), (-35, -35)])
    return plate


def support_rail(name):
    return s3d.extrude(name, s3d.rect(690.0, 100.0), 5.0, both=True)
