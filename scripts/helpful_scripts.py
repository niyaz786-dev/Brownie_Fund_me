from brownie import accounts, network, config, MockV3Aggregator

LOCAL_BLOCKCHAIN_ENVIRONMENTS = ["development", "ganache-local", "mainnet-fork-dev"]

DECIMALS = 8
STARTING_PRICE = 2000 * 10**8  

def get_account():
    if network.show_active() in LOCAL_BLOCKCHAIN_ENVIRONMENTS:
        return accounts[0]  
    else:
        return accounts.add(config["wallets"]["from_key"])




def deploy_mocks():
    print(f"The active network is {network.show_active()}")
    print("Deploying Mocks...")
    if len(MockV3Aggregator) <= 0:
        mock = MockV3Aggregator.deploy(
            DECIMALS,
            STARTING_PRICE,
            {"from": get_account(), "required_confs": 1}  
        )
        print(f"Mocks Deployed! {mock.address}")
    else:
        print("Mocks already deployed!")
