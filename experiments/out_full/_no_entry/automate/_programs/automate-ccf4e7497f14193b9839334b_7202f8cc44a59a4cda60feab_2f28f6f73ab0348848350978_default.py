import sand3d as s3d


def park_bench():
    bench_base = bench_base_body()
    hinged_panel = backrest(bench_base, "hinged_panel", x=-137.7, y=-1000, z=275, rx=-90)
    return s3d.assembly("park_bench", bench_base, hinged_panel)


def backrest(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinged_panel = s3d.at(hinged_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinged_panel, frame, kind="continuous")
    return hinged_panel


def bench_base_body():
    part_a_piece = s3d.transform(part_a("bench_base_part_a"), x=162.3, y=0, z=137.5, rx=0, ry=0, rz=0)
    bench_board_1 = s3d.transform(
        block("bench_base_bench_board_1", 600, 2000, 50), x=-289.36, y=0, z=583.84, rx=0, ry=59.68, rz=0
    )
    bench_board_2 = s3d.transform(
        block("bench_base_bench_board_2", 600, 2000, 50), x=162.3, y=0, z=300, rx=0, ry=0, rz=0
    )
    return s3d.group("bench_base", part_a_piece, bench_board_1, bench_board_2)


def hinged_panel_body(name):
    piece = s3d.transform(block(f"{name}_piece", 600, 2000, 25), x=-162.24, y=-252.65, z=1000, rx=90, ry=0, rz=59.68)
    return s3d.group(name, piece)


def part_a(name, width=600, length=2000, height=275):
    top_t = height * 25 / 275
    leg = width / 12
    top = s3d.at(s3d.extrude("top", s3d.rect(width, length), top_t, both=True), z=height / 2 - top_t / 2)
    supports = s3d.at(
        s3d.extrude("leg", s3d.rect(leg, leg), height - top_t),
        on=s3d.grid(2, 2, width - leg, length - leg),
        z=-height / 2,
    )
    return s3d.join(top, supports)


def block(name, sx=600, sy=2000, sz=50):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
