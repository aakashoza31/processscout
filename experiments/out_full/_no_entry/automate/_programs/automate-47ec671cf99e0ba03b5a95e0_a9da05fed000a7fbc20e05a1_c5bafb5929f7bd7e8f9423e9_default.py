import math
import sand3d as s3d


def threaded_plug_fitting():
    socket_housing = socket_housing_body()
    plug_carrier = plug(socket_housing, "plug_carrier", x=-0.02, y=0.05, z=29.36)
    return s3d.assembly("threaded_plug_fitting", socket_housing, plug_carrier)


def plug(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plug_carrier = s3d.at(plug_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", plug_carrier, frame, kind="prismatic", range=(-26.8, 0))
    s3d.joint(f"{name}_spin", plug_carrier, frame, kind="continuous")
    return plug_carrier


def socket_housing_body():
    threaded_socket_piece = threaded_socket("threaded_socket")
    threaded_socket_piece = s3d.transform(threaded_socket_piece, x=-0.02, y=0.05, z=11.13, rx=0, ry=0, rz=0)
    return s3d.group("socket_housing", threaded_socket_piece)


def plug_carrier_body(name):
    plug_carrier_piece = threaded_plug(f"{name}_piece")
    plug_carrier_piece = s3d.transform(plug_carrier_piece, x=-0.42, y=0.31, z=6.92, rx=0, ry=0, rz=180)
    return s3d.group(name, plug_carrier_piece)


def threaded_socket(
    name,
    d=48,
    barrel_d=39,
    bore_d=30,
    height=18,
    barrel_h=15,
    datum=0.33,
    pitch=5,
    groove_d=2.2,
    mouth_d=32,
    thread_phase=2,
):
    flange_h = height - barrel_h
    bottom = datum - height / 2
    base = s3d.at(s3d.extrude(name, s3d.circle(d), flange_h), z=bottom)
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(barrel_d), barrel_h), z=bottom + flange_h)
    s3d.join(base, barrel)
    socket_bore(base, bore_d, mouth_d)
    thread_groove(base, bore_d, pitch, height, groove_d, bottom, thread_phase)
    return base


def socket_bore(ob, diameter, mouth):
    s3d.hole(ob, diameter, on=ob.face("top"), csk=(mouth, 90))
    s3d.hole(ob, diameter, on=ob.face("bottom"), csk=(mouth, 90))


def thread_groove(ob, diameter, pitch, height, width, bottom, phase):
    tool = s3d.wire("thread groove", s3d.helix(diameter, pitch, height + 2 * pitch), width)
    tool = s3d.at(tool, z=bottom - pitch / 2 - phase)
    s3d.cut(ob, tool)


def threaded_plug(name, shank_d=28.5, shank_l=13, head_d=36, head_l=3, pitch=5, ridge_d=2):
    axis_z = -0.42
    low = axis_z - shank_l / 2
    shank = s3d.at(s3d.extrude(name, s3d.circle(shank_d), shank_l, both=True), z=axis_z)
    head = s3d.at(s3d.cylinder("head", head_d, head_l), z=low + shank_l)
    ridge = thread_ridges(shank_d, shank_l, pitch, ridge_d, low)
    return s3d.join(shank, head, ridge)


def thread_ridges(d, length, pitch, ridge_d, low):
    ridge = s3d.wire("thread", s3d.helix(d, pitch, length + 2 * pitch), ridge_d)
    ridge = s3d.at(ridge, z=low - pitch, rz=180)
    limit = s3d.at(s3d.cylinder("trim", d + 2 * ridge_d, length), z=low)
    return s3d.intersect(ridge, limit)
