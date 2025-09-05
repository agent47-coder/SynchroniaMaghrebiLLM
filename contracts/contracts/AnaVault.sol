// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

contract AnaVault {
    address public owner;
    uint256 public dailyLimit;       // wei
    uint256 public spentToday;       // wei
    uint256 public lastDay;          // day index

    event Deposited(address indexed from, uint256 amount);
    event Spent(address indexed to, uint256 amount);
    event DailyLimitChanged(uint256 newLimit);

    modifier onlyOwner() { require(msg.sender == owner, "not owner"); _; }

    constructor(uint256 _dailyLimit) payable {
        owner = msg.sender;
        dailyLimit = _dailyLimit;
        lastDay = _day(now());
    }

    receive() external payable { emit Deposited(msg.sender, msg.value); }
    function deposit() external payable { emit Deposited(msg.sender, msg.value); }

    function setDailyLimit(uint256 _limit) external onlyOwner {
        dailyLimit = _limit;
        emit DailyLimitChanged(_limit);
    }

    function spend(address payable _to, uint256 _amount) external onlyOwner {
        _resetIfNewDay();
        require(_amount <= address(this).balance, "insufficient vault balance");
        require(spentToday + _amount <= dailyLimit, "exceeds daily limit");
        spentToday += _amount;
        (bool ok, ) = _to.call{value: _amount}("");
        require(ok, "transfer failed");
        emit Spent(_to, _amount);
    }

    function previewAvailable() public view returns (uint256) {
        uint256 available = dailyLimit;
        if (_day(now()) == lastDay) {
            if (spentToday >= available) return 0;
            available -= spentToday;
        }
        uint256 bal = address(this).balance;
        return available < bal ? available : bal;
    }

    function _resetIfNewDay() internal {
        uint256 today = _day(now());
        if (today != lastDay) {
            lastDay = today;
            spentToday = 0;
        }
    }
    function now() internal view returns (uint256) { return block.timestamp; }
    function _day(uint256 t) internal pure returns (uint256) { return t / 1 days; }
}
