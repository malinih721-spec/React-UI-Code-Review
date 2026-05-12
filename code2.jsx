import React from "react";

function UserCard(props) {
  const user = props.user;

  return (
    <div className="card">
      <h2>{user.name}</h2>
      <p>{user.email}</p>
      <button onClick={() => alert(user.name)}>
        Show Name
      </button>
    </div>
  );
}

export default UserCard;