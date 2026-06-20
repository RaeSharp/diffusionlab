import argparse
from diffusionlab.config import load_config
from diffusionlab.random_walk import simulate_random_walk
from diffusionlab.analysis import compute_msd, summarize_results
from diffusionlab.io import save_dataframe, save_json
from diffusionlab.plotting import plot_trajectories, plot_msd_fit


def main():
    parser = argparse.ArgumentParser(
        description="DiffusionLab: 2D random walk simulation"
    )

    parser.add_argument("--config", required=True, help="path to config json")
    parser.add_argument("--out", required=True, help="output directory")

    args = parser.parse_args()

    # 1. load config
    config = load_config(args.config)

    # 2. run simulation
    traj = simulate_random_walk(config)

    # 3. analysis
    msd = compute_msd(traj)
    summary = summarize_results(msd, config)

    # 4. save outputs
    save_dataframe(traj, f"{args.out}/trajectories.csv")
    save_dataframe(msd, f"{args.out}/msd.csv")
    save_json(summary, f"{args.out}/summary.json")

    # 5. plots
    plot_trajectories(traj, f"{args.out}/trajectories.png")
    plot_msd_fit(msd, summary, f"{args.out}/msd_fit.png")

    print("✔ Done:", args.out)


if __name__ == "__main__":
    main()