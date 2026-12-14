import math
import sand3d as s3d


def v_block_fixture():
    v_block_base = v_block_base_body()
    stop_carriage = carriage(v_block_base, "stop_carriage", x=-36.41, z=5.79, rx=180, ry=-15)
    return s3d.assembly("v_block_fixture", v_block_base, stop_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    stop_carriage = s3d.at(stop_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", stop_carriage, frame, kind="prismatic", range=(-25.6, 28.3))
    return stop_carriage


def v_block_base_body():
    v_block_piece = v_block("v_block")
    v_block_piece = s3d.transform(v_block_piece, x=0, y=0, z=30, rx=0, ry=0, rz=0)
    return s3d.group("v_block_base", v_block_piece)


def stop_carriage_body(name):
    piece = stop_plate(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-15.3, rx=0, ry=0, rz=90)
    return s3d.group(name, piece)


def v_block(name, w=100, d=60, h=60, rim=5, slope=15, relief=5, pitch=10, count=4):
    rise = math.tan(math.radians(slope))
    top_mid = h / 2 - w / 2 * rise
    outline = s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2 - w * rise)])
    stock = s3d.extrude(name, outline, d, both=True)
    stock = s3d.at(stock, rx=90)
    bed = top_mid - (d / 2 - rim) / math.cos(math.radians(slope))
    stock = cut_v(stock, w * 2, d, bed, slope)
    origin_x = -w / 2 + pitch * 2 + rim + relief / 2
    frames = s3d.grid(
        count,
        1,
        pitch,
        on=s3d.Frame(
            (origin_x, 0, bed + origin_x * rise),
            normal=(-math.sin(math.radians(slope)), 0, math.cos(math.radians(slope))),
            up=(0, 1, 0),
        ),
    )
    return relief_grooves(stock, frames, d - 2 * rim, relief, h)


def cut_v(stock, length, width, bed, slope):
    profile = s3d.poly([(0, 0), (-width, width), (width, width)])
    tool = s3d.extrude("V groove", profile, length, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    tool = s3d.transform(tool, ry=-slope, z=bed)
    return s3d.cut(stock, tool)


def relief_grooves(stock, frames, width, depth, clearance):
    tool = s3d.extrude("relief", s3d.rect(depth, width), clearance)
    tool = s3d.at(tool, z=-depth)
    return s3d.cut(stock, s3d.at(tool, on=frames))


def stop_plate(name):
    return s3d.extrude(name, s3d.rect(50.0, 4.0), 30.0, both=True)
