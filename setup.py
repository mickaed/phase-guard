from setuptools import setup, find_packages

setup(
    name="phase-guard",
    version="0.1.0",
    description="Deterministic context stabilization and zero-LLM loop interceptor for autonomous agents",
    author="Semantic Gyroscope Protocol",
    license="Apache-2.0",
    packages=find_packages(),
    python_requires=">=3.8",
    keywords=["ai-agents", "loop-prevention", "deterministic-memory", "mcp", "semantic-gyroscope"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
)