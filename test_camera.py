from camera import Camera


def test_camera_pos(benchmark):
    camera = Camera(1000, 1000, 800, 600)
    benchmark(camera.pos, 100, 200)
