import sand3d as s3d


def workbench():
    frame_ = frame_body()
    handle = spinning_handle(frame_, "handle", x=-780.75, y=170.1, z=109.96, rx=180, rz=-51)
    return s3d.assembly("workbench", frame_, handle)


def spinning_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle = s3d.at(handle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", handle, frame, kind="continuous")
    return handle


def frame_body():
    work_surface_piece = work_surface("work_surface")
    work_surface_piece = s3d.transform(work_surface_piece, x=0, y=-0.05, z=55, rx=0, ry=0, rz=0)
    bearing_block_1 = bearing_block("bearing_block_1")
    bearing_block_1 = s3d.transform(bearing_block_1, x=-780.75, y=170.1, z=141.71, rx=0, ry=0, rz=0)
    bearing_block_2 = bearing_block("bearing_block_2")
    bearing_block_2 = s3d.transform(bearing_block_2, x=780.75, y=170.1, z=141.71, rx=0, ry=0, rz=0)
    support_post_piece = rod("support_post", d=38.1, length=381)
    support_post_piece = s3d.transform(support_post_piece, x=-780.75, y=228.55, z=300.46, rx=0, ry=0, rz=0)
    return s3d.group("frame", work_surface_piece, bearing_block_1, bearing_block_2, support_post_piece)


def handle_body(name):
    handle_piece = rod(f"{name}_piece", d=5, length=381)
    handle_piece = s3d.transform(handle_piece, x=0, y=0, z=-190.5, rx=0, ry=0, rz=0)
    return s3d.group(name, handle_piece)


def work_surface(name):
    return s3d.extrude(name, s3d.rect(1625.0, 609.6), 109.92, both=True)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def bearing_block(name, w=63.5, length=269.3):
    block = s3d.extrude(name, s3d.rect(w, length), w, both=True)
    bore_d = 38.1
    bore_a = s3d.hole(block, bore_d, on=s3d.grid(1, 1).move(y=58.45))
    bore_b = s3d.hole(bore_a, bore_d, on=s3d.grid(1, 1).move(y=-58.45))
    bore_c = s3d.hole(bore_b, 6, on=s3d.grid(1, 1))
    return bore_c
