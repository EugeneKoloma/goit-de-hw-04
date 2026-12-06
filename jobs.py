import argparse
import time

from pyspark.sql import SparkSession


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("variant", type=int, choices=(1, 2, 3))
    parser.add_argument("--hold", type=int, default=900, help="Seconds to keep the Spark UI open.")
    args = parser.parse_args()
    spark = (SparkSession.builder.master("local[2]")
             .config("spark.sql.shuffle.partitions", "2")
             .config("spark.sql.adaptive.enabled", "true")
             .appName(f"GoIT HW04 - variant {args.variant}").getOrCreate())
    spark.sparkContext.setLogLevel("ERROR")
    previous = None
    try:
        data = spark.read.csv("data/nuek-vuh3.csv", header=True, inferSchema=True)
        processed = (data.repartition(2).where("final_priority < 3")
                     .select("unit_id", "final_priority").groupBy("unit_id").count())

        if args.variant == 3:
            previous = processed.cache()
        if args.variant in (2, 3):
            processed.collect()

        rows = processed.where("count > 2").collect()
        print(f"Variant {args.variant}: {len(rows)} rows; UI ready", flush=True)
        time.sleep(args.hold)
    finally:
        if previous is not None:
            previous.unpersist()
        spark.stop()


if __name__ == "__main__":
    main()
