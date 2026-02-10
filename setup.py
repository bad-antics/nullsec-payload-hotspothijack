from setuptools import setup,find_packages
setup(name="nullsec-payload-hotspothijack",version="2.0.0",author="bad-antics",description="WiFi hotspot hijacking detection and prevention",packages=find_packages(where="src"),package_dir={"":"src"},python_requires=">=3.8")
