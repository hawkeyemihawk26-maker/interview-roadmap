import json
import os

def inject_batch10():
    file_path = "src/data/roadmap-data.json"
    
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Find the web3-blockchain domain
    web3_domain = None
    for item in data:
        if item.get("slug") == "web3-blockchain":
            web3_domain = item
            break

    if not web3_domain:
        print("Error: web3-blockchain domain not found.")
        return

    # Initialize interviewVault if it doesn't exist
    if "interviewVault" not in web3_domain:
        web3_domain["interviewVault"] = []

    batch10_questions = [
        {
            "id": "web3-91",
            "question": "What is Danksharding and how do 'Blobs' improve Ethereum scalability?",
            "answer": "Danksharding is the current scaling roadmap for Ethereum, replacing the original plan of having 64 separate shard chains. It introduces a new transaction type called a 'Blob-carrying transaction' (EIP-4844 / Proto-Danksharding). \n\nBlobs are large packets of data that are attached to transactions but are not accessible to the EVM execution. They are stored by consensus nodes for a limited time (~2-4 weeks) before being deleted. This drastically reduces the cost of data availability for Layer 2 Rollups, as they no longer need to post their data as expensive `calldata` on Layer 1. This lowers L2 transaction fees by orders of magnitude.",
            "diagram": "graph TD\n    Tx[Transaction] -->|Carries| Blob[Data Blob]\n    Blob -->|Stored In| Consensus[Consensus Layer]\n    Tx -->|Executed In| EVM[Execution Layer]\n    EVM -.->|Cannot Access| Blob\n    L2[Layer 2] -->|Posts Data As| Blob\n    \n    style Blob fill:#fbb,stroke:#333"
        },
        {
            "id": "web3-92",
            "question": "Explain the Checks-Effects-Interactions pattern and why it prevents Reentrancy attacks.",
            "answer": "The Checks-Effects-Interactions pattern is a fundamental security best practice in Solidity to prevent reentrancy attacks. It dictates the order of operations within a function:\n\n1. **Checks**: Validate all conditions, inputs, and state prerequisites (e.g., `require` statements).\n2. **Effects**: Update the state variables of the current contract (e.g., reducing user balance).\n3. **Interactions**: Interact with external contracts or transfer ether (e.g., calling `payable(user).send(amount)`).\n\nBy updating the state (Effects) *before* making the external call (Interactions), any reentrant call back to the contract will see the updated state (e.g., balance is already zero) and fail, thwarting the attack.",
            "diagram": "sequenceDiagram\n    autonumber\n    Contract->>Contract: 1. Checks (require balance >= amount)\n    Contract->>Contract: 2. Effects (balance = balance - amount)\n    Contract->>Attacker: 3. Interactions (transfer funds)\n    Attacker->>Contract: Reentrant Call (fallback)\n    Contract->>Contract: 1. Checks (FAILS: balance is 0)"
        },
        {
            "id": "web3-93",
            "question": "How do Algorithmic Stablecoins differ from Fiat-backed Stablecoins, and what is the 'Death Spiral' risk?",
            "answer": "Fiat-backed stablecoins (like USDC, USDT) are backed 1:1 by real fiat currency held in bank reserves. They are centralized but generally stable.\n\nAlgorithmic stablecoins (like the defunct UST) use algorithms and smart contracts to manage the supply of tokens to maintain a peg, often using a secondary volatile token (like LUNA) as a share to absorb volatility. When demand for the stablecoin is high, new stablecoins are minted and the volatile token is burned. When demand is low, stablecoins are burned to mint the volatile token.\n\nThe **Death Spiral** occurs when confidence is lost. Users redeem the stablecoin for the volatile token to exit, hyper-inflating the supply of the volatile token and crashing its price. This causes further panic, more redemptions, and the complete collapse of both tokens as the peg cannot be maintained.",
            "diagram": "graph TD\n    Stable[Algorithmic Stablecoin] <-->|Peg Mechanism| Volatile[Volatile Token]\n    Stable -->|Panic Selling| Drop[Price Drops Below Peg]\n    Drop -->|Triggers| Mint[Mint Volatile Token to Burn Stable]\n    Mint -->|Causes| Inflation[Hyper-inflation of Volatile Token]\n    Inflation -->|Leads To| Collapse[Complete Collapse/Death Spiral]\n    \n    style Collapse fill:#f99,stroke:#333"
        },
        {
            "id": "web3-94",
            "question": "What is Decentralized Identity (DID) and what are Verifiable Credentials?",
            "answer": "Decentralized Identity (DID) is a new type of identifier that enables verifiable, decentralized digital identity. Unlike traditional identifiers (like email or username) controlled by third parties, a DID is owned and controlled by the individual. It is usually a string tied to a public/private key pair on a blockchain.\n\n**Verifiable Credentials (VCs)** are digital proofs of qualifications, achievements, or claims issued by an authority (e.g., a university issuing a degree). The issuer signs the claim with their private key. The user stores this VC in their wallet. When a verifier needs proof, the user can present the VC. The verifier uses the issuer's public DID to verify the signature without needing to contact the issuer directly, preserving privacy and efficiency.",
            "diagram": "graph LR\n    Issuer[Issuer e.g., University] -->|Issues VC| Holder[Holder/User Wallet]\n    Holder -->|Presents Proof| Verifier[Verifier e.g., Employer]\n    Verifier -->|Checks DID| Blockchain[Blockchain/DID Registry]\n    Blockchain -->|Verifies Authenticity| Verifier"
        },
        {
            "id": "web3-95",
            "question": "What was 'The Merge' in Ethereum and how did it change the network's economics?",
            "answer": "The Merge refers to the event in September 2022 when the original Ethereum execution layer merged with the Beacon Chain (the new proof-of-stake consensus layer). This marked the end of Proof-of-Work (PoW) and the full transition to Proof-of-Stake (PoS) for Ethereum.\n\n**Economic Changes**:\n1. **Drastic Reduction in Issuance**: Under PoW, Ethereum issued ~13,000 ETH per day to miners. Under PoS, it issues only ~1,700 ETH per day to validators. This reduced issuance by ~88%.\n2. **Deflationary Potential**: Combined with EIP-1559 (which burns base transaction fees), the reduced issuance means that when network activity is high, more ETH is burned than issued, making ETH a deflationary asset.\n3. **Energy Efficiency**: Energy consumption dropped by ~99.95%.",
            "diagram": "graph TD\n    PoW[Proof of Work Chain] -->|Merged Into| PoS[Proof of Stake Chain]\n    PoW -->|High Issuance| ETH[ETH Supply]\n    PoS -->|Low Issuance| ETH\n    Activity[High Network Activity] -->|Burns Fee| ETH\n    ETH -->|Net Effect| Deflation[Potential Deflation]"
        },
        {
            "id": "web3-96",
            "question": "Explain Smart Contract Upgradeability and the Proxy Pattern.",
            "answer": "By default, smart contracts are immutable once deployed. To fix bugs or add features, developers use the **Proxy Pattern** for upgradeability. \n\nThis pattern involves two contracts:\n1. **Proxy Contract**: Holds the state (data/variables) and the address of the current implementation contract. Users interact with the proxy.\n2. **Implementation Contract**: Holds the logic (code). \n\nWhen a user calls the proxy, it uses `delegatecall` to execute the logic in the implementation contract but runs it within the proxy's context (modifying the proxy's storage). To upgrade, the owner simply deploys a new implementation contract and updates the address stored in the proxy contract. Common standards include Transparent Proxy and UUPS (Universal Upgradeable Proxy Standard).",
            "diagram": "graph LR\n    User[User] -->|Calls| Proxy[Proxy Contract Storage]\n    Proxy -->|delegatecall| LogicV1[Logic Contract V1]\n    Admin[Admin] -->|Upgrades to| LogicV2[Logic Contract V2]\n    Proxy -->|delegatecall| LogicV2\n    \n    style Proxy fill:#ccf,stroke:#333"
        },
        {
            "id": "web3-97",
            "question": "What are the core challenges of sustainable economics in GameFi (Play-to-Earn)?",
            "answer": "GameFi, or Play-to-Earn (P2E), integrates blockchain finance with gaming. While popular, many early models (like Axie Infinity) struggled with sustainability. The core challenges include:\n\n1. **Ponzi-nomics**: Early models relied on continuous new player growth to fund the rewards of existing players. When growth slowed, the economy collapsed.\n2. **Hyper-inflation**: Games often minted tokens as rewards without adequate 'sinks' (ways to spend or burn tokens), leading to massive inflation and price drops.\n3. **Extractors vs Players**: Attracting 'yield farmers' who only play to extract value and sell tokens, rather than players who play for fun and spend money in the ecosystem.\n\nSustainable models focus on 'Play-and-Earn', balancing token emission with real utility, cosmetic purchases, and fun gameplay that encourages spending.",
            "diagram": "graph TD\n    Inflow[New Players/Investment] -->Pool[Reward Pool]\n    Pool -->|Earned By| Players[Players]\n    Players -->|Sell on Market| Dump[Price Drop]\n    Sink[Token Sinks: Upgrades/Cosmetics] -->|Burns/Recycles| Pool\n    \n    style Dump fill:#fbb,stroke:#333\n    style Sink fill:#bfb,stroke:#333"
        },
        {
            "id": "web3-98",
            "question": "What is a Web3 Social Graph and how do platforms like Lens or Farcaster differ from Web2 social media?",
            "answer": "A Web3 Social Graph is a decentralized map of interconnections between people, organizations, and content on the blockchain. In Web2 (Facebook, Twitter), the platform owns the social graph (your followers, your data). If you leave the platform, you lose your network.\n\nIn Web3 (Lens Protocol, Farcaster):\n1. **User Ownership**: You own your profile (often as an NFT) and your social graph. It is stored on a public or decentralized network.\n2. **Portability**: You can connect your wallet to any dApp built on that protocol and retain your followers and posts. A new app can instantly access the existing social graph without starting from zero.\n3. **Censorship Resistance**: Content is stored on decentralized storage, making it harder for a single entity to censor or deplatform users.",
            "diagram": "graph TD\n    Web2[Web2: Siloed] --> FB[Facebook Graph]\n    Web2 --> TW[Twitter Graph]\n    \n    Web3[Web3: Shared & Owned] --> Profile[User Profile NFT]\n    Profile --> App1[Lens App A]\n    Profile --> App2[Lens App B]\n    Profile --> App3[Lens App C]\n    \n    style Web3 fill:#bfb,stroke:#333"
        },
        {
            "id": "web3-99",
            "question": "Explain a Sandwich Attack in DeFi and how users can protect themselves.",
            "answer": "A Sandwich Attack is a prominent form of MEV extraction on Automated Market Makers (AMMs) like Uniswap. It occurs when a searcher spots a large pending swap transaction in the public mempool that will significantly move the price of an asset.\n\nThe attack works in three steps, all bundled in the same block:\n1. **Front-run**: The attacker places a transaction *before* the victim's, buying the asset the victim is about to buy, pushing the price up.\n2. **Victim's Tx**: The victim's transaction executes at a worse price (high slippage), pushing the price up even further.\n3. **Back-run**: The attacker immediately sells the asset at the now higher price, locking in a risk-free profit.\n\n**Protection**: Users can protect themselves by setting a low slippage tolerance (e.g., 0.1%) or using private RPC relays like Flashbots Protect that bypass the public mempool.",
            "diagram": "sequenceDiagram\n    autonumber\n    Attacker->>DEX: 1. Buy Asset (Front-run)\n    Victim->>DEX: 2. Buy Asset (Worse Price)\n    Attacker->>DEX: 3. Sell Asset (Profit)"
        },
        {
            "id": "web3-100",
            "question": "What are the primary hurdles to mass adoption of Web3, and what solutions are emerging?",
            "answer": "Despite its potential, Web3 faces several massive hurdles to mass adoption:\n\n1. **User Experience (UX)**: Managing seed phrases, paying gas fees, and the fear of losing funds due to a single mistake is a barrier for non-technical users.\n2. **Scalability & Cost**: High gas fees and slow transaction times on networks like Ethereum during peak times.\n3. **Security**: Frequent hacks, scams, and lack of consumer protection.\n\n**Emerging Solutions**:\n- **Account Abstraction (EIP-4337)**: Enabling social recovery (no seed phrases), sponsor gas fees, and face-id login for crypto wallets.\n- **Layer 2 Rollups**: Making transactions pennies and extremely fast while retaining Ethereum's security.\n- **Wallet Guardrails**: Tools that simulate transactions before signing to warn users of potential drains or scams.",
            "diagram": "graph TD\n    Hurdle1[Seed Phrases] --> Sol1[Account Abstraction]\n    Hurdle2[High Gas Fees] --> Sol2[L2 Rollups/Danksharding]\n    Hurdle3[Scams/Hacks] --> Sol3[Tx Simulation/Guardrails]\n    \n    style Sol1 fill:#bfb,stroke:#333\n    style Sol2 fill:#bfb,stroke:#333\n    style Sol3 fill:#bfb,stroke:#333"
        }
    ]

    # Append new questions
    existing_ids = [q["id"] for q in web3_domain["interviewVault"]]
    
    added_count = 0
    for q in batch10_questions:
        if q["id"] not in existing_ids:
            web3_domain["interviewVault"].append(q)
            added_count += 1

    # Save the updated data
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Successfully added {added_count} questions. Total questions now: {len(web3_domain['interviewVault'])}")

if __name__ == "__main__":
    inject_batch10()
