from ellipse_morse_harmonic_active import *

CONFIG = SimConfig(interaction = "morse", deformable = True, aspect_ratio = 1.0, KT = 0.0)

## Set its various parameters:
# packing fraction and system size
CONFIG.set_syspar(phi = 0.8, L= 20)
# activity
CONFIG.set_actpar(v0 = 0.0, D_r = 0.01, P_act = 0., A_act = -0.5, B_act = -0.5)
# Deformable-particle parameters
CONFIG.set_defpar(tau = 3, mu = 0.5 ,K = 1.0, incom_K = False)
# simulation run
CONFIG.set_runpar(num_threads = 8, dt = 0.005, tot_time = 1e2, interval = 200, seed = 12345 )

meta_data_1 = CONFIG.get_meta_data()
meta_data_2, traj_ellipses = run_simulation(CONFIG)

meta_data = {**meta_data_1, **meta_data_2}

data_ellipses = {
    "meta": { **meta_data},
    **traj_ellipses}

# Output controls
save_data: bool = True
save_hdf5: bool = False
make_out_movie: bool = True
plot_potential:bool = False
output_prefix: str = 'morse'
movie_fps: int = 10
movie_dpi: int =  100

stem = f"{output_prefix}__phi_{CONFIG.phi:.2f}_v0_{CONFIG.v0:.2f}_Dr_{CONFIG.D_r}_tau_{CONFIG.tau:.2f}_mu_{CONFIG.mu:.2f}_K_{CONFIG.K:.2f}_asr_{CONFIG.aspect_ratio}_deform_{CONFIG.deformable}_P{CONFIG.P_act}_A{CONFIG.A_act}_B{CONFIG.B_act}"
if save_data:
    out_npy = Path(f"{stem}.npy")
    #np.save(out_npy, data_ellipses, allow_pickle=True)
    np.save(out_npy, np.array(data_ellipses, dtype=object), allow_pickle=True,)
    print(f"saved data: {out_npy}")

if save_hdf5:
    out_hdf = Path(f"{stem}.h5")
    save_hdf5_output(out_hdf, data_ellipses, CONFIG)
    print(f"saved HDF5 data: {out_hdf}")

if make_out_movie and traj_ellipses["x"].shape[1]> 0:
    out_mp4 = Path(f"{stem}.mp4")
    out_snap = Path(f"{stem}.png")
    make_movie(traj_ellipses, CONFIG, out_mp4, out_snap, movie_fps, movie_dpi, plot_pot=plot_potential)
    print(f"saved movie: {out_mp4}")
