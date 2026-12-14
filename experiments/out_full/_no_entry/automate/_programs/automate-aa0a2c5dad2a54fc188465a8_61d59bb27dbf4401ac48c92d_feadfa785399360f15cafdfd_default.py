import math
import sand3d as s3d


def part_f_assembly():
    part_f = part_f_body()
    swinging_arm = crank_arm(part_f, "swinging_arm", x=-1264.6, z=1066.8, rx=90)
    folding_brace = support_brace(swinging_arm, "folding_brace", x=1477.84, y=-375.71, rz=-34.07)
    return s3d.assembly("part_f_assembly", part_f, swinging_arm, folding_brace)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_arm = s3d.at(swinging_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_arm, frame, kind="continuous")
    return swinging_arm


def support_brace(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_brace = s3d.at(folding_brace_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", folding_brace, frame, kind="continuous")
    return folding_brace


def part_f_body():
    pivot_block_piece = s3d.transform(pivot_block("part_f_pivot_block"), x=478.24, y=12.7, z=63.5, rx=0, ry=0, rz=0)
    upright_post_piece = s3d.transform(
        upright_post("part_f_upright_post"), x=-1239.2, y=12.7, z=558.8, rx=0, ry=0, rz=0
    )
    base_rail_piece = s3d.transform(base_rail("part_f_base_rail"), x=5.4, y=12.7, z=25.4, rx=0, ry=0, rz=0)
    return s3d.group("part_f_body", pivot_block_piece, upright_post_piece, base_rail_piece)


def swinging_arm_body(name):
    swinging_arm_piece = s3d.transform(swing_arm(f"{name}_piece"), x=738.92, y=-187.86, z=12.7, rx=90, ry=0, rz=-12.35)
    return s3d.group(name, swinging_arm_piece)


def folding_brace_body(name):
    folding_brace_crossbar = s3d.transform(crossbar(f"{name}_crossbar"), x=571.5, y=25.4, z=-12.7, rx=90, ry=0, rz=0)
    folding_brace_angled_brace = s3d.transform(
        angled_brace(f"{name}_angled_brace"), x=189.74, y=-223.02, z=-12.7, rx=90, ry=0, rz=90
    )
    return s3d.group(name, folding_brace_crossbar, folding_brace_angled_brace)


def swing_arm(name, sx=1524, sy=25.4, sz=50.8):
    return block(name, sx, sy, sz)


def crossbar(name, sx=1143, sy=25.4, sz=50.8):
    return block(name, sx, sy, sz)


def angled_brace(name, w=446.04, t=25.4, h=560.32, lean=33.3):
    angle = math.radians(lean)
    stock_width = (w - h * math.tan(angle)) / math.cos(angle)
    toe_run = stock_width * math.cos(angle)
    toe_rise = stock_width * math.sin(angle)
    top_run = stock_width / math.cos(angle)
    outline = s3d.poly(
        [(-w / 2, -h / 2 + toe_rise), (-w / 2 + toe_run, -h / 2), (w / 2, h / 2), (w / 2 - top_run, h / 2)]
    )
    brace = s3d.extrude(name, outline, t, both=True)
    return s3d.at(brace, rx=90)


def pivot_block(name, sx=70.32, sy=25.4, sz=25.4):
    return block(name, sx, sy, sz)


def upright_post(name, sx=50.8, sy=25.4, sz=1016):
    return block(name, sx, sy, sz)


def base_rail(name, sx=2540, sy=25.4, sz=50.8):
    return block(name, sx, sy, sz)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
