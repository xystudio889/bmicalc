version=1.0.0

gui: bmicalc.py setup.py
	python -m nuitka --remove-output --msvc=latest --company-name="xystudio" --copyright="Copyright ? 2025 xystudio" --trademarks="?xystudio?" --product-version=$(version) --standalone --file-description="bmi¼ÆËãÆ÷" --product-name="bmicalc" bmicalc.py --file-version=$(version) --windows-console-mode="disable" --enable-plugin=tk-inter
	python -m build