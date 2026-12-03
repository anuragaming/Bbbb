import argparse
from alembic import command
from alembic.config import Config

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("command",choices=["migrate"]); args=parser.parse_args()
    cfg=Config("alembic.ini"); command.upgrade(cfg,"head")
if __name__=="__main__": main()
