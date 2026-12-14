import sand3d as s3d


def sliding_rod_mount():
    mount = mount_body()
    rod = sliding_rod_(mount, "rod", x=0.03, y=390.4, z=124.99, rx=-90)
    return s3d.assembly("sliding_rod_mount", mount, rod)


def sliding_rod_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod = s3d.at(rod_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod, frame, kind="prismatic", range=(0, 269.1))
    return sliding_rod


def mount_body():
    flanged_sleeve_piece = s3d.transform(flanged_sleeve("mount_piece"), x=0.03, y=67.04, z=124.99)
    return s3d.group("mount", flanged_sleeve_piece)


def rod_body(name):
    sliding_rod_piece = s3d.transform(sliding_rod(f"{name}_piece"), z=-525, rx=90)
    return s3d.group(name, sliding_rod_piece)


def sliding_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(95.0), 1050.0, both=True), rx=90)


def flanged_sleeve(name, length=1155, bore=95, shaft=155, flange_width=250, flange_thickness=30):
    tube = s3d.transform(s3d.at(s3d.tube("sleeve", shaft, bore, length), rx=90), y=562.5)
    flange = s3d.transform(
        s3d.at(
            s3d.extrude("flange", s3d.rect(flange_width, flange_width), flange_thickness, both=True),
            rx=90,
        ),
        y=-577.5,
    )
    s3d.join(tube, flange)
    return tube
