import sand3d as s3d


def pipe_stand():
    fixed_support = fixed_support_body()
    sliding_support = support(fixed_support, "sliding_support", x=-0.04, y=49.95, z=0.01, rx=90, rz=180)
    return s3d.assembly("pipe_stand", fixed_support, sliding_support)


def support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_support = s3d.at(sliding_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_support, frame, kind="prismatic", range=(0, 100))
    return sliding_support


def fixed_support_body():
    pipe_support_1 = s3d.transform(pipe_support("pipe_support_1"), x=-0.04, y=49.95, z=72.51, rx=0, ry=0, rz=0)
    return s3d.group("fixed_support", pipe_support_1)


def sliding_support_body(name):
    piece = s3d.transform(pipe_support(f"{name}_piece"), x=0, y=72.5, z=-100, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def pipe_support(name, width=260, thick=20, height=145, bore=54):
    half = width / 2
    bottom = -height / 2
    top = height / 2
    foot_top = bottom + thick
    seat_z = top - 10
    profile = s3d.poly(
        [
            (-half, bottom),
            (-half, foot_top),
            (-103, foot_top),
            (-42, top),
            (-27, top),
            s3d.arc((0, seat_z), bore / 2, 157, 383),
            (27, top),
            (42, top),
            (103, foot_top),
            (half, foot_top),
            (half, bottom),
        ]
    )
    part = s3d.at(s3d.extrude(name, profile, thick, both=True), rx=90)
    window = s3d.at(
        s3d.extrude(
            "window",
            s3d.poly([(-63, foot_top), (63, foot_top), (40, 5.5), (-40, 5.5)]),
            thick + 2,
            both=True,
        ),
        rx=90,
    )
    s3d.cut(part, window)
    return part
