import sand3d as s3d


def roller_cradle():
    frame_ = frame_body()
    sliding_axle = roller_axle(frame_, "sliding_axle", x=-0.04, y=-0.03, z=215.91, ry=-90)
    return s3d.assembly("roller_cradle", frame_, sliding_axle)


def roller_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle = s3d.at(sliding_axle_body(f"{name}"), on=frame)
    slide_frame = s3d.local(parent, -0.04, -0.03, 215.91, 0, -90, 0)
    s3d.joint(f"{name}_slide", axle, slide_frame, kind="prismatic", range=(-49.5, 49.5))
    s3d.joint(f"{name}_spin", axle, slide_frame, kind="continuous")
    return axle


def frame_body():
    side_rail_1 = s3d.transform(block("side_rail_1_piece", 19.05, 495.3, 114.3), x=-0.04, y=101.57, z=57.16, rz=90)
    end_support_1 = s3d.transform(end_support("end_support_1_piece"), x=238.08, y=-0.03, z=127.01, rz=90)
    end_support_2 = s3d.transform(end_support("end_support_2_piece"), x=-238.17, y=-0.03, z=127.01, rz=90)
    side_rail_2 = s3d.transform(block("side_rail_2_piece", 19.05, 495.3, 114.3), x=-0.04, y=-101.63, z=57.16, rz=90)
    guide_rail = s3d.transform(block("guide_rail_piece", 19.05, 457.2, 95.25), x=-0.04, y=-0.03, z=66.69, rz=90)
    base_plate = s3d.transform(block("base_plate_piece", 457.2, 184.15, 19.05), x=-0.04, y=-0.03, z=9.54)
    return s3d.group("frame", side_rail_1, end_support_1, end_support_2, side_rail_2, guide_rail, base_plate)


def sliding_axle_body(name):
    piece = s3d.transform(axle(f"{name}_piece"), x=0, y=0, z=0, rx=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def end_support(name, width=184.15, thickness=19.05, height=254, bore_d=25.4, bore_z=88.9):
    half_w = width / 2
    half_h = height / 2
    top_half = thickness * 5 / 6
    run = (width - 2 * top_half) / 2
    shoulder = half_h - run
    outline = [
        (-half_w, -half_h),
        (half_w, -half_h),
        (half_w, shoulder),
        (top_half, half_h),
        (-top_half, half_h),
        (-half_w, shoulder),
    ]
    plate = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(0, 1, 0)))
    return plate


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 495.3, both=True), rx=90)
