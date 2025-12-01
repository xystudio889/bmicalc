import bmicalc
import argparse

def main():
    parser = argparse.ArgumentParser(description='BMI计算器')
    parser.add_argument('height', type=float, help='身高(单位:米)')
    parser.add_argument('weight', type=float, help='体重(单位:公斤)')
    args = parser.parse_args()
    bmi = bmicalc.bmi_calc(args.height, args.weight)
    print(f"您的BMI为{bmi:.2f}")

if __name__ == '__main__':
    main()