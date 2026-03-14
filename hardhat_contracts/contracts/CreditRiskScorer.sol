// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract CreditRiskScorer {

    address public owner;

    struct RiskAssessment {
        address wallet;
        uint256 riskScore;
        uint256 collateralAmount;
        uint256 maxLoanAmount;
        uint256 interestRate;
        uint256 timestamp;
        bool isApproved;
    }

    struct LoanOffer {
        uint256 offerId;
        address borrower;
        uint256 loanAmount;
        uint256 interestRate;
        uint256 term;
        bool active;
        uint256 expiresAt;
    }

    mapping(address => RiskAssessment) public assessments;
    mapping(uint256 => LoanOffer) public loanOffers;
    uint256 public loanOfferCounter;

    uint256 public constant MAX_LTV = 75;
    uint256 public constant MIN_COLLATERAL = 1e15;

    event RiskAssessmentSubmitted(address indexed wallet, uint256 riskScore, uint256 maxLoanAmount);
    event LoanOfferCreated(uint256 indexed offerId, address indexed borrower, uint256 loanAmount);
    event LoanOfferAccepted(uint256 indexed offerId, address indexed borrower);

    modifier onlyOwner() {
        require(msg.sender == owner, "Not owner");
        _;
    }

    constructor() {
        owner = msg.sender;
    }

    function submitRiskAssessment(
        address wallet,
        uint256 riskScore,
        uint256 collateralAmount
    ) external onlyOwner {
        require(wallet != address(0), "Invalid wallet");
        require(riskScore <= 100, "Invalid score");
        require(collateralAmount >= MIN_COLLATERAL, "Insufficient collateral");

        uint256 maxLoan = (collateralAmount * MAX_LTV) / 100;
        uint256 interestRate = _calculateInterestRate(riskScore);
        bool isApproved = riskScore <= 60;

        assessments[wallet] = RiskAssessment({
            wallet: wallet,
            riskScore: riskScore,
            collateralAmount: collateralAmount,
            maxLoanAmount: maxLoan,
            interestRate: interestRate,
            timestamp: block.timestamp,
            isApproved: isApproved
        });

        emit RiskAssessmentSubmitted(wallet, riskScore, maxLoan);
    }

    function createLoanOffer(
        address borrower,
        uint256 loanAmount,
        uint256 term
    ) external onlyOwner {
        RiskAssessment memory a = assessments[borrower];
        require(a.isApproved, "Not approved");
        require(loanAmount <= a.maxLoanAmount, "Exceeds max loan");
        require(term >= 7 && term <= 365, "Invalid term");

        uint256 offerId = loanOfferCounter++;
        loanOffers[offerId] = LoanOffer({
            offerId: offerId,
            borrower: borrower,
            loanAmount: loanAmount,
            interestRate: a.interestRate,
            term: term,
            active: true,
            expiresAt: block.timestamp + 7 days
        });

        emit LoanOfferCreated(offerId, borrower, loanAmount);
    }

    function acceptLoanOffer(uint256 offerId) external {
        LoanOffer storage offer = loanOffers[offerId];
        require(offer.active, "Offer not active");
        require(msg.sender == offer.borrower, "Not borrower");
        require(block.timestamp <= offer.expiresAt, "Offer expired");

        offer.active = false;
        emit LoanOfferAccepted(offerId, msg.sender);
    }

    function getAssessment(address wallet) external view returns (RiskAssessment memory) {
        return assessments[wallet];
    }

    function _calculateInterestRate(uint256 riskScore) internal pure returns (uint256) {
        if (riskScore <= 30) return 300;
        if (riskScore <= 60) return 500;
        if (riskScore <= 80) return 800;
        return 1200;
    }
}
